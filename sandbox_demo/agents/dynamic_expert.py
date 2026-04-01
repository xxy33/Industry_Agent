"""通用动态专家 — 接收动态生成的 persona 作为 System Prompt 进行发言"""

from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
from sandbox_demo.config import LLM_BASE_URL, LLM_API_KEY, LLM_MODEL_NAME

# Shared LLM instance
_llm = None


def _get_llm():
    global _llm
    if _llm is None:
        _llm = ChatOpenAI(
            model=LLM_MODEL_NAME,
            api_key=LLM_API_KEY,
            base_url=LLM_BASE_URL,
            max_tokens=2000,
            temperature=0.7,
        )
    return _llm


RESPONSE_FORMAT_INSTRUCTIONS = """

## 回复格式要求
1. 先用 2-3 句话分析当前工况或回应其他专家的观点
2. 给出你的操作建议，使用表格：

| 操作变量 | 调节方向 | 建议幅度 | 理由 |
|---------|---------|---------|------|

3. 明确指出你的底线（哪些不能妥协）和可以商量的部分
4. 用中文回复，语气专业，不超过 500 字
"""


def get_expert_response(
    expert: dict,
    trigger_description: str,
    debate_history: list,
    equipment_context: str = "",
    debate_framing: str = "",
    current_round: int = 1,
    all_experts: list = None,
) -> str:
    """
    通用专家发言函数。

    Args:
        expert: 专家信息 dict，必须包含 id, name, persona
        trigger_description: 工况描述
        debate_history: 辩论历史 [{role, expert_id, expert_name, content, round}]
        equipment_context: 图谱检索的设备上下文
        debate_framing: 辩论模式（紧急/优化）
        current_round: 当前轮次
        all_experts: 所有参与辩论的专家列表（让当前专家知道有谁参与）
    """
    llm = _get_llm()

    # Build system prompt from persona
    system_prompt = expert["persona"] + RESPONSE_FORMAT_INSTRUCTIONS

    # Build context
    context_parts = []
    if debate_framing:
        context_parts.append(debate_framing)

    if all_experts:
        participants = ", ".join(
            f"{e['icon']} {e['name']}({e['title']})" for e in all_experts if e["id"] != expert["id"]
        )
        context_parts.append(f"参与讨论的其他专家: {participants}")

    if equipment_context:
        context_parts.append(f"## 知识图谱检索结果\n{equipment_context}")

    # Build user message
    if current_round == 1 and not any(e for e in debate_history if e.get("expert_id") != expert["id"]):
        # First expert to speak in round 1
        user_msg = f"当前工况信号：{trigger_description}\n\n"
        if context_parts:
            user_msg += "\n\n".join(context_parts) + "\n\n"
        user_msg += "请基于你的专业立场，分析当前工况并提出你的操作建议。"
    else:
        user_msg = f"当前工况：{trigger_description}\n\n"
        if context_parts:
            user_msg += "\n\n".join(context_parts) + "\n\n"

        # Add debate history
        if debate_history:
            user_msg += "## 辩论历史\n"
            for entry in debate_history:
                expert_label = f"{entry.get('expert_name', entry['role'])}"
                user_msg += f"\n### {expert_label}（第{entry['round']}轮）\n{entry['content']}\n"

        user_msg += (
            f"\n\n现在是第{current_round}轮，请以 **{expert['name']}（{expert['title']}）** 的身份发言。"
            f"回应其他专家的观点，坚持你的核心立场，但可以在非底线问题上妥协。"
        )

    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(content=user_msg),
    ]

    response = llm.invoke(messages)
    return response.content
