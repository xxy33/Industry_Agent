"""动态专家规划模块 — 基于图谱子图，由 LLM 决定需要哪些专家并生成详细 persona"""

import json
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
from sandbox_demo.config import LLM_BASE_URL, LLM_API_KEY, LLM_MODEL_NAME

PLANNER_SYSTEM_PROMPT = """你是一个工业智能体系统的专家规划器。你的任务是：根据当前的工况信息和知识图谱检索结果，决定需要召集哪几位虚拟专家来讨论这个问题，并为每位专家生成极其详细的身份设定。

## 规划原则

1. **专家数量**：根据问题涉及的子系统数量决定，通常 2-4 位。不要超过 4 位。
2. **专家选取依据**：每位专家必须对应图谱中一个明确的设备子系统或职能领域。
3. **立场对立性**：至少要有两位专家的核心立场存在潜在冲突（如产量 vs 排放、效率 vs 安全）。
4. **知识来源**：每位专家的知识必须锚定在图谱中的具体设备、传感器和操作法则上，不能凭空编造。

## 专家身份设定要求（persona 字段，必须 800 字以上）

每位专家的 persona 必须包含以下全部要素：

### 基本信息
- 姓名（虚构但真实感强的中文名）、年龄、性别
- 职称和所属部门（如"燃烧调控主管工程师"）
- 从业年限和核心专长

### 专业背景
- 教育背景（本科/硕士/博士专业方向）
- 职业经历（在哪些电厂工作过、处理过什么典型事故）
- 最擅长的操作变量和工艺环节

### 性格与决策风格
- 决策倾向（激进/保守/务实）
- 面对冲突时的行为模式（坚持己见/善于妥协/用数据说话）
- 口头禅或语言习惯

### 核心立场与底线
- 在当前工况下的首要目标（明确、具体）
- 可以妥协的方面
- 绝不妥协的底线（红线）

### 掌握的操作变量
- 列出该专家负责的具体操作变量及其正常范围
- 该专家最关注的传感器读数

### 决策依据
- 引用图谱中的具体操作法则/标准作为决策依据
- 该专家会参考的历史案例类型

## 输出格式

严格输出 JSON，不要输出其他内容：

```json
{
  "reasoning": "简要说明为什么选择这些专家（2-3句话）",
  "experts": [
    {
      "id": "英文标识符，如 combustion_expert",
      "name": "专家姓名",
      "title": "职称（10字以内）",
      "domain": "负责领域（20字以内）",
      "stance_summary": "核心立场（一句话，30字以内）",
      "icon": "emoji图标，如 🔧 🛡 🌡 💨 ⚗",
      "persona": "800字以上的详细身份设定（按上述结构）"
    }
  ]
}
```
"""


def plan_experts(
    trigger_description: str,
    trigger_type: str,
    equipment_context: str,
    debate_framing: str = "",
) -> dict:
    """
    根据工况和图谱上下文，规划需要哪些专家并生成 persona。

    返回:
        {
            "reasoning": str,
            "experts": [
                {
                    "id": str,
                    "name": str,
                    "title": str,
                    "domain": str,
                    "stance_summary": str,
                    "icon": str,
                    "persona": str  (详细 system prompt)
                },
                ...
            ]
        }
    """
    llm = ChatOpenAI(
        model=LLM_MODEL_NAME,
        api_key=LLM_API_KEY,
        base_url=LLM_BASE_URL,
        max_tokens=8000,
        temperature=0.7,
    )

    user_prompt = f"""## 当前任务模式
{debate_framing}

## 工况描述
{trigger_description}

## 知识图谱检索结果（设备拓扑 + 操作法则）
{equipment_context}

请根据以上信息，规划需要召集的专家团队，并为每位专家生成详细的身份设定（persona 至少 800 字）。
"""

    messages = [
        SystemMessage(content=PLANNER_SYSTEM_PROMPT),
        HumanMessage(content=user_prompt),
    ]

    response = llm.invoke(messages)
    content = response.content

    # Extract JSON
    try:
        if "```json" in content:
            json_str = content.split("```json")[1].split("```")[0].strip()
        elif "```" in content:
            json_str = content.split("```")[1].split("```")[0].strip()
        else:
            json_str = content.strip()
        result = json.loads(json_str)
    except (json.JSONDecodeError, IndexError):
        # Fallback: return 2 default experts
        result = _fallback_experts(trigger_description)

    # Validate
    if "experts" not in result or len(result["experts"]) < 2:
        result = _fallback_experts(trigger_description)

    return result


def _fallback_experts(trigger_description: str) -> dict:
    """LLM 解析失败时的兜底专家配置"""
    return {
        "reasoning": "LLM 规划失败，使用默认双专家配置",
        "experts": [
            {
                "id": "process_expert",
                "name": "王建国",
                "title": "燃烧调控主管",
                "domain": "炉排系统与燃烧控制",
                "stance_summary": "优先保障炉况稳定和蒸汽产出",
                "icon": "🔧",
                "persona": (
                    "王建国，男，48岁，高级工程师，燃烧调控主管。毕业于浙江大学热能工程专业，硕士学位。"
                    "在垃圾焚烧行业工作23年，先后在光大环境、中国天楹等企业任职，处理过上百次炉况异常。"
                    "擅长通过炉排速度、一次风配比、推料器行程的协调调节来恢复燃烧稳定性。"
                    "决策风格务实，善于用数据说话，口头禅是'先稳住炉子再说别的'。"
                    "核心立场：维持蒸汽流量在85±2 t/h，炉温900-1050°C。"
                    "可以妥协：短时间内接受排放轻微偏高（不超过限值120%）。"
                    "绝不妥协：炉况恶化导致灭炉或爆管。"
                    "负责变量：一次风总量(80k-130k)、一次风段1-6占比、推料器行程(400-800mm)、"
                    "干燥/燃烧/燃尽炉排行程。最关注传感器：炉膛温度、蒸汽流量、料层厚度、烟气氧量。"
                ),
            },
            {
                "id": "safety_expert",
                "name": "李敏华",
                "title": "安环总监",
                "domain": "排放控制与安全合规",
                "stance_summary": "排放达标是不可逾越的红线",
                "icon": "🛡",
                "persona": (
                    "李敏华，女，42岁，注册环保工程师，安环总监。毕业于同济大学环境工程专业，博士学位。"
                    "曾在生态环境部门工作5年后转入企业，对环保法规有深刻理解。"
                    "擅长烟气脱硝(SNCR/SCR)、脱硫(SDA)系统的精细调控。"
                    "决策风格保守严谨，面对冲突时坚持原则但愿意倾听技术论证。"
                    "口头禅是'合规是底线，不是目标'。"
                    "核心立场：SO2<80mg/m³、NOx<250mg/m³、炉温≥850°C(二噁英红线)。"
                    "可以妥协：在排放安全裕度充足时，接受适度激进的工艺操作。"
                    "绝不妥协：任何可能导致排放超标的操作，即使是短时超标。"
                    "依据标准：GB 18485-2014《生活垃圾焚烧污染控制标准》、CJJ 128-2017。"
                    "负责变量：SNCR/SCR氨水流量、SDA石灰浆流量、冷却水流量。"
                    "最关注传感器：SO2、NOx、颗粒物、CO、炉膛温度。"
                ),
            },
        ],
    }
