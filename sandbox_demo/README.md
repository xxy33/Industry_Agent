# 任务二：智能体辩论沙盘推演系统

系统根据 Neo4j 知识图谱**动态生成**专家团队（数量和身份由 LLM 根据图谱子图决定），多位虚拟专家进行多轮辩论推演，自动检测冲突，达成共识则输出方案，死锁则告警等待人工介入。

---

## 快速启动

### 前置条件

- Python 3.10+
- LLM API（支持 OpenAI 兼容接口的任意提供商）
- Neo4j 数据库

### 第一步：安装 Neo4j 并导入图谱数据

```bash
# macOS (Homebrew)
brew install neo4j

# 设置密码（首次）
rm -rf /opt/homebrew/var/neo4j/data/dbms/auth*
/opt/homebrew/opt/neo4j/bin/neo4j-admin dbms set-initial-password 123456789

# 启动
brew services start neo4j

# 验证
cypher-shell -u neo4j -p 123456789 "RETURN 1;"
```

导入知识图谱数据：

```bash
cd knowledge_graph
pip3 install neo4j streamlit pyvis

python3 -m pipeline.build_graph --init-schema
python3 -m pipeline.build_graph --source csv
python3 -m pipeline.build_graph --source reports --limit 24
python3 -m pipeline.build_graph --source standards
python3 -m pipeline.build_graph --source policies
python3 -m pipeline.build_graph --source topology
```

### 第二步：配置 LLM 并启动

```bash
cd sandbox_demo
pip3 install -r requirements.txt
```

通过环境变量配置 LLM（支持任意 OpenAI 兼容接口）：

```bash
# === Anthropic Claude ===
export LLM_BASE_URL="https://api.anthropic.com/v1"
export LLM_API_KEY="sk-ant-..."
export LLM_MODEL_NAME="claude-sonnet-4-20250514"

# === OpenAI ===
# export LLM_BASE_URL="https://api.openai.com/v1"
# export LLM_API_KEY="sk-..."
# export LLM_MODEL_NAME="gpt-4o"

# === DeepSeek ===
# export LLM_BASE_URL="https://api.deepseek.com/v1"
# export LLM_API_KEY="sk-..."
# export LLM_MODEL_NAME="deepseek-chat"

# === 本地 Ollama ===
# export LLM_BASE_URL="http://localhost:11434/v1"
# export LLM_API_KEY="ollama"
# export LLM_MODEL_NAME="qwen2.5:14b"

# 启动
cd ..
python3 sandbox_demo/main.py
```

浏览器打开 **http://localhost:7860**

### 第三步：验证

1. 「专家团队」Tab 应在推演开始后显示 LLM 动态生成的专家卡片
2. 「知识图谱检索」Tab 应显示 Neo4j 连接状态和检索到的设备/规则
3. 选择 Demo 场景「料层堆积+炉温偏低」，点击「开始推演」
4. 观察多位专家轮流发言，最终达成共识或触发死锁

---

## 系统架构

### LangGraph 状态图

```
START
  → parse_input           根据触发类型设置辩论框架（紧急处置/优化探讨）
  → retrieve_knowledge    查询 Neo4j 图谱，检索关联设备和操作法则
  → plan_experts          LLM 分析图谱子图，动态决定 N 个专家及其详细 persona
  → expert_speak          专家轮流发言（循环直到所有专家发完一轮）
  → detect_conflict       评估多方冲突程度和趋势
      ├── consensus       → synthesize → END（共识方案）
      ├── deadlock        → deadlock_alert → END（死锁告警，等待人工介入）
      └── continue        → increment_round → expert_speak（下一轮辩论）
```

### 动态专家生成流程（仿 MiroFish）

```
工况输入 + 图谱子图
    ↓
plan_experts（LLM）
    ↓ 输出 JSON
{
  "reasoning": "为什么选这些专家",
  "experts": [
    {
      "id": "combustion_expert",
      "name": "张建华",
      "title": "燃烧控制主管工程师",
      "domain": "炉排系统与燃烧控制",
      "stance_summary": "必须立即恢复炉温至850度以上",
      "icon": "🔥",
      "persona": "800+字的详细身份设定（含背景、性格、底线、操作变量...）"
    },
    ...
  ]
}
```

每位专家的 `persona` 直接作为该专家的 System Prompt，包含：
- 基本信息（姓名、年龄、职称、从业年限）
- 专业背景（教育、职业经历、核心专长）
- 性格与决策风格（激进/保守、口头禅）
- 核心立场与底线（首要目标、可妥协点、绝不妥协的红线）
- 掌握的操作变量及正常范围
- 决策依据（引用图谱中的具体法则/标准）

---

## 配置说明

所有配置在 `sandbox_demo/config.py`，均支持环境变量覆盖：

| 配置项 | 环境变量 | 默认值 | 说明 |
|--------|---------|--------|------|
| `LLM_BASE_URL` | `LLM_BASE_URL` | `https://api.anthropic.com/v1` | LLM API 地址 |
| `LLM_API_KEY` | `LLM_API_KEY` 或 `ANTHROPIC_API_KEY` | - | API 密钥 |
| `LLM_MODEL_NAME` | `LLM_MODEL_NAME` | `claude-sonnet-4-20250514` | 模型名称 |
| `NEO4J_URI` | `NEO4J_URI` | `bolt://localhost:7687` | Neo4j 连接地址 |
| `NEO4J_USER` | `NEO4J_USER` | `neo4j` | Neo4j 用户名 |
| `NEO4J_PASSWORD` | `NEO4J_PASSWORD` | `123456789` | Neo4j 密码 |

---

## 前端界面（4 个 Tab）

| Tab | 内容 |
|-----|------|
| **专家团队** | 每位专家的卡片（姓名/职称/领域/立场），点击展开查看完整 System Prompt |
| **辩论过程** | 多专家轮流发言，每位用独立图标和名字标识 |
| **知识图谱检索** | Neo4j 连接状态 + 检索到的设备拓扑和操作法则（含来源文件溯源） |
| **推演结果** | 共识方案（含各专家最终意见）或死锁告警（含矛盾焦点和各方立场） |

---

## 两种触发模式

| | 异常信号 | 生产需求 |
|---|---|---|
| 场景 | 系统监测到异常，紧急处置 | 工程师提出优化目标 |
| 专家行为 | 紧迫，快速诊断+纠偏 | 从容，充分探讨利弊 |
| Demo 场景 | 料层堆积+炉温偏低 / 极端工况双重危机 | 优化蒸汽产率至90t/h / 降低氨水消耗 |

---

## 文件结构

```
工业智能体/
├── sandbox_demo/                    # 任务二：沙盘推演系统
│   ├── main.py                      # Gradio 前端（4个Tab）
│   ├── graph.py                     # LangGraph 状态图编排
│   ├── state.py                     # SandboxState 类型定义
│   ├── config.py                    # 所有配置项（LLM / Neo4j / 辩论参数）
│   ├── requirements.txt             # Python 依赖
│   ├── agents/
│   │   ├── expert_planner.py        # 动态专家规划（LLM 生成专家团队 + persona）
│   │   └── dynamic_expert.py        # 通用动态专家（接收 persona 作为 System Prompt）
│   ├── knowledge/
│   │   └── mock_graph.py            # Neo4j 图谱接口（含 fallback）
│   ├── detection/
│   │   └── conflict.py              # 多方冲突检测 + 死锁判定
│   └── triggers/
│       └── anomaly.py               # 异常检测规则 + 4个 Demo 场景
├── knowledge_graph/                 # 任务一：知识图谱构建
│   ├── config.py                    # Neo4j 连接配置
│   ├── pipeline/build_graph.py      # 图谱导入主入口
│   ├── parsers/                     # CSV / 报告 / 标准 / 政策 解析器
│   ├── graph/                       # Neo4j 节点/关系写入 + 设备拓扑
│   └── app/                         # Streamlit 可视化界面
├── batch_output/                    # 数据：分钟级 CSV 运行数据
├── control_strategies/              # 数据：2820 份工况诊断报告
├── policy&standard/                 # 数据：法规标准
└── incpapers/                       # 数据：学术论文
```

---

## 常见问题

### Q: Neo4j 连接失败？
```bash
brew services info neo4j     # 检查是否运行
curl http://localhost:7474    # 检查 HTTP 端口
```

### Q: 端口 7860 被占用？
```bash
lsof -i :7860 -t | xargs kill -9
```

### Q: 如何换用其他 LLM？
修改环境变量即可，参见上方「第二步」中的配置示例（OpenAI / DeepSeek / Ollama）。

### Q: Neo4j 不可用时能否运行？
可以。系统会自动 fallback 到内置硬编码数据，辩论仍可正常进行，但知识图谱 Tab 会显示「离线」。

### Q: 如何清空图谱重新导入？
```bash
cd knowledge_graph
python3 -m pipeline.build_graph --clear
python3 -m pipeline.build_graph --init-schema
# 然后重新执行导入命令
```

---

## 待完成的工作

- [ ] **FAISS 向量索引**：对 2820 份工况报告建向量索引，检索最相似的历史工况作为专家参考
- [ ] **CSV 数据驱动的异常触发**：读取实时 CSV 数据，自动检测异常并触发辩论
- [ ] **共识方案结构化**：辩论结束后由 LLM 综合各方意见，输出标准化调控建议表
- [ ] **任务三对接**：死锁告警后的人工介入入口 + 专家指令翻译为 Skill 规则
