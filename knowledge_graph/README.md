# 工业知识图谱系统（单设备 Pilot）

## 系统简介

基于Neo4j的垃圾焚烧发电厂知识图谱系统，实现设备、传感器、操作规则的可视化查询。

**核心特性**：
- ✅ **零幻觉**：所有节点和关系都来自实际文档，每个节点都可追溯到原文证据
- ✅ **可视化查询**：Streamlit界面，关键词搜索 + pyvis图谱展示
- ✅ **完整溯源**：每个节点显示source_file和source_text
- ✅ **分阶段导入**：支持单独导入CSV、报告、标准、政策数据

**一期范围**：
- 目标设备：8#炉及其上下游
- 数据范围：24小时运行数据（2025-03-03）
- 节点规模：~265个节点 + ~350条关系

---

## 安装步骤

### 1. 安装Neo4j数据库

**下载安装**：
- 访问 [Neo4j官网](https://neo4j.com/download/) 下载社区版
- 默认安装路径：`C:\Program Files\Neo4j Desktop`（Windows）
- 默认连接：`bolt://localhost:7687`
- 默认用户名：`neo4j`
- 默认密码：安装时设置

**启动Neo4j**：
```bash
# 方式1：Neo4j Desktop（推荐）
# 打开Neo4j Desktop，启动本地数据库

# 方式2：命令行
neo4j console
```

### 2. 安装Python依赖

```bash
cd d:/项目/工业智能体/knowledge_graph
pip install -r requirements.txt
```

### 3. 配置数据库密码

编辑 `config.py`，修改Neo4j密码：

```python
NEO4J_PASSWORD = "your_actual_password"  # 替换为你的密码
```

---

## 使用方法

### 1. 初始化Neo4j Schema

```bash
python -m pipeline.build_graph --init-schema
```

创建约束和全文索引。

### 2. 导入数据（按顺序执行）

```bash
# 导入设备和传感器节点（从CSV）
python -m pipeline.build_graph --source csv

# 导入操作规则（从24份报告）
python -m pipeline.build_graph --source reports --limit 24

# 导入排放限值（从GB18485-2014标准）
python -m pipeline.build_graph --source standards

# 导入违规判定规则（从政策文件）
python -m pipeline.build_graph --source policies

# 补充上下游拓扑关系（硬编码）
python -m pipeline.build_graph --source topology
```

### 3. 启动可视化界面

```bash
streamlit run app/main.py
```

浏览器自动打开 `http://localhost:8501`

---

## 验证方法

### 1. Neo4j Browser验证

打开浏览器访问 `http://localhost:7474`，执行Cypher查询：

```cypher
// 查看节点统计
MATCH (n) RETURN labels(n), count(n) ORDER BY count(n) DESC;

// 预期结果：
// PhysicalDevice: ~20
// SensorData: ~45
// OperationRule: ~200

// 查看炉膛节点的邻居
MATCH (d:PhysicalDevice {name:"8#炉炉膛"})-[*1..2]-(n) RETURN * LIMIT 50;
```

### 2. Streamlit界面验证

1. **搜索"8#炉"**：
   - 应返回炉膛、炉排、风系统等设备
   - 点击"查看"显示上下游拓扑 + 传感器 + 规则

2. **搜索"炉温"**：
   - 应返回"8#炉炉膛上部温度"传感器
   - 关联规则："炉膛温度≥850℃"

3. **搜索"850"**：
   - 应返回炉温下限规则
   - 显示来源文件和原文证据

4. **点击任意节点**：
   - 右侧面板显示source_file（来源文件）
   - 显示source_text（原文片段）

---

## 项目结构

```
knowledge_graph/
├── config.py                    # Neo4j连接参数 + 数据路径
├── requirements.txt             # Python依赖
├── parsers/                     # 数据解析器
│   ├── device_vocab.py          # 静态设备词典（防幻觉核心）
│   ├── csv_parser.py            # CSV列名→设备/传感器
│   ├── report_parser.py         # Markdown报告→操作规则
│   ├── standard_parser.py       # 标准文件→排放限值
│   └── policy_parser.py         # 政策文件→违规判定
├── graph/                       # Neo4j图操作
│   ├── schema.py                # 创建约束和索引
│   ├── node_writer.py           # 节点写入（幂等）
│   ├── rel_writer.py            # 关系写入（幂等）
│   └── upstream_rules.py        # 硬编码上下游拓扑
├── pipeline/                    # 导入流程
│   └── build_graph.py           # 主入口（支持--source参数）
└── app/                         # Streamlit应用
    ├── main.py                  # 主应用
    └── neo4j_client.py          # 查询封装
```

---

## 防幻觉保障

| 保障措施 | 实现方式 |
|---------|---------|
| **设备拆解100%准确** | 手工静态词典（device_vocab.py），覆盖全部46列 |
| **上下游关系无虚构** | 硬编码于upstream_rules.py，不从文本提取 |
| **数值限值可回溯** | 正则提取原文 + source_text保存原句 |
| **操作记录不失真** | 仅提取报告中HH:MM调增/减格式行 |
| **界面展示有来源** | 所有节点强制展示source_file，用户可验证 |

---

## 常见问题

### Q1: Neo4j连接失败？
- 检查Neo4j是否启动（访问 http://localhost:7474）
- 检查config.py中的密码是否正确
- 检查端口是否被占用（默认7687）

### Q2: 导入数据时报错？
- 确保先执行 `--init-schema` 创建约束
- 检查数据路径是否正确（config.py中的CSV_PATH等）
- 查看错误日志，可能是文件不存在或格式问题

### Q3: Streamlit界面空白？
- 确保已完成数据导入（至少执行csv、reports、topology）
- 检查Neo4j是否有数据（使用Neo4j Browser验证）
- 查看Streamlit控制台错误信息

### Q4: 搜索不到结果？
- 尝试搜索"8#炉"、"炉温"、"850"等关键词
- 确保全文索引已创建（`--init-schema`）
- 检查节点类型过滤是否正确

---

## 二期扩展规划

- 纳入学术论文摘要（AcademicPaper节点）
- 扩展至全厂设备（多炉查询）
- 时序趋势查询（1周/1月历史数据）
- 规则推荐功能

---

## 联系方式

如有问题，请查看项目文档或联系开发者。