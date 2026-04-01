"""冲突检测与死锁判定模块 — 支持多方专家"""

import json
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
from sandbox_demo.config import LLM_BASE_URL, LLM_API_KEY, LLM_MODEL_NAME, DEADLOCK_SEVERITY_THRESHOLD, MIN_ROUNDS_FOR_DEADLOCK

CONFLICT_DETECTION_PROMPT = """你是一个多方冲突调解评估器。你需要分析多位专家的辩论，评估各方之间的冲突程度。

请严格输出以下JSON格式（不要输出其他内容）：
```json
{
    "conflict_points": [
        {
            "variable": "操作变量名称",
            "gap_severity": 0.0到1.0之间的数值,
            "positions": {
                "专家A的名字": "专家A的立场",
                "专家B的名字": "专家B的立场"
            }
        }
    ],
    "overall_severity": 0.0到1.0之间的数值,
    "trend": "escalating 或 stable 或 converging",
    "consensus_possible": true或false,
    "compromise_suggestion": "建议的折中方案（一句话）"
}
```

评分标准：
- 0.0-0.3: 分歧很小，容易达成共识
- 0.3-0.5: 存在分歧但可以协商
- 0.5-0.7: 分歧较大，需要各方妥协
- 0.7-0.9: 严重冲突，各方立场对立
- 0.9-1.0: 完全死锁，不可调和

trend判断：
- converging: 各方在向彼此靠拢，分歧在缩小
- stable: 分歧没有明显变化
- escalating: 分歧在扩大，各方更加对立
"""


def detect_conflict(debate_history: list, current_round: int, experts: list = None) -> dict:
    llm = ChatOpenAI(
        model=LLM_MODEL_NAME,
        api_key=LLM_API_KEY,
        base_url=LLM_BASE_URL,
        max_tokens=1000,
        temperature=0.0,
    )

    history_text = ""
    for entry in debate_history:
        name = entry.get("expert_name", entry.get("role", "未知"))
        icon = entry.get("icon", "")
        history_text += f"\n### {icon} {name}（第{entry['round']}轮）\n{entry['content']}\n"

    expert_info = ""
    if experts:
        expert_info = "参与辩论的专家：\n"
        for e in experts:
            expert_info += f"- {e.get('icon', '')} {e['name']}（{e.get('title', '')}）: {e.get('stance_summary', '')}\n"

    messages = [
        SystemMessage(content=CONFLICT_DETECTION_PROMPT),
        HumanMessage(content=(
            f"{expert_info}\n"
            f"当前是第{current_round}轮辩论结束。\n\n"
            f"辩论记录：\n{history_text}\n\n"
            f"请评估冲突程度。"
        )),
    ]

    response = llm.invoke(messages)
    content = response.content

    try:
        if "```json" in content:
            json_str = content.split("```json")[1].split("```")[0].strip()
        elif "```" in content:
            json_str = content.split("```")[1].split("```")[0].strip()
        else:
            json_str = content.strip()
        result = json.loads(json_str)
    except (json.JSONDecodeError, IndexError):
        result = {
            "conflict_points": [],
            "overall_severity": 0.5,
            "trend": "stable",
            "consensus_possible": True,
            "compromise_suggestion": "无法解析冲突评估结果",
        }

    return result


def is_deadlock(conflict_result: dict, current_round: int) -> bool:
    severity = conflict_result.get("overall_severity", 0)
    trend = conflict_result.get("trend", "stable")
    consensus_possible = conflict_result.get("consensus_possible", True)

    return (
        severity >= DEADLOCK_SEVERITY_THRESHOLD
        and current_round >= MIN_ROUNDS_FOR_DEADLOCK
        and trend in ("escalating", "stable")
        and not consensus_possible
    )


def is_consensus(conflict_result: dict) -> bool:
    severity = conflict_result.get("overall_severity", 1.0)
    trend = conflict_result.get("trend", "stable")
    return severity < 0.3 or (severity < 0.5 and trend == "converging")


def format_deadlock_alert(conflict_result: dict, debate_history: list) -> str:
    alert = "# !! 死锁告警 - 需要人工介入 !!\n\n"
    alert += f"**冲突严重程度**: {conflict_result['overall_severity']:.1%}\n"
    alert += f"**冲突趋势**: {conflict_result['trend']}\n\n"
    alert += "## 矛盾焦点\n\n"

    for cp in conflict_result.get("conflict_points", []):
        alert += f"### {cp.get('variable', '未知')}（分歧度: {cp.get('gap_severity', 0):.1%}）\n"
        positions = cp.get("positions", {})
        if positions:
            for expert_name, position in positions.items():
                alert += f"- **{expert_name}**: {position}\n"
        alert += "\n"

    alert += "---\n"
    alert += "**系统建议**: 请人类专家综合评估后做出最终决断。\n"
    if conflict_result.get("compromise_suggestion"):
        alert += f"**调解器建议**: {conflict_result['compromise_suggestion']}\n"
    return alert


def format_consensus(conflict_result: dict) -> str:
    summary = "# 共识达成\n\n"
    summary += f"**冲突程度**: {conflict_result['overall_severity']:.1%}（已收敛）\n\n"
    if conflict_result.get("compromise_suggestion"):
        summary += f"**折中方案**: {conflict_result['compromise_suggestion']}\n"
    return summary
