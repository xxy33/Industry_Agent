"""LangGraph 状态图定义 — 动态多专家辩论沙盘推演"""

from langgraph.graph import StateGraph, END
from sandbox_demo.state import SandboxState
from sandbox_demo.agents.expert_planner import plan_experts
from sandbox_demo.agents.dynamic_expert import get_expert_response
from sandbox_demo.detection.conflict import (
    detect_conflict, is_deadlock, is_consensus,
    format_deadlock_alert, format_consensus,
)
from sandbox_demo.knowledge.mock_graph import get_equipment_context


def parse_input_node(state: SandboxState) -> dict:
    """解析输入，根据触发类型设置辩论框架"""
    if state["trigger_type"] == "anomaly":
        framing = (
            "【紧急异常处置模式】系统检测到异常信号，需要立即诊断原因并给出纠偏方案。"
            "请优先考虑快速恢复正常工况，时间紧迫，尽量在1-2轮内达成共识。"
        )
    else:
        framing = (
            "【生产优化模式】工程师提出了一个生产优化需求，需要你们讨论可行的优化路径。"
            "请在保障安全合规的前提下，充分探讨各种方案的利弊，不必急于达成共识。"
        )
    return {
        "debate_framing": framing,
        "current_round": 1,
        "current_expert_index": 0,
        "debate_history": [],
        "experts": [],
        "expert_reasoning": "",
        "conflict_points": [],
        "conflict_severity": 0.0,
        "conflict_trend": "stable",
        "deadlock_detected": False,
        "consensus_reached": False,
        "final_recommendation": "",
        "deadlock_alert": "",
    }


def retrieve_knowledge_node(state: SandboxState) -> dict:
    """检索知识库：设备关联 + 操作法则"""
    trigger = state["trigger_description"]
    equipment_context = get_equipment_context(trigger)
    return {
        "equipment_context": equipment_context,
        "retrieved_cases": [],
        "retrieved_rules": [],
    }


def plan_experts_node(state: SandboxState) -> dict:
    """动态规划专家团队：基于图谱子图，由 LLM 决定需要哪些专家"""
    result = plan_experts(
        trigger_description=state["trigger_description"],
        trigger_type=state["trigger_type"],
        equipment_context=state.get("equipment_context", ""),
        debate_framing=state.get("debate_framing", ""),
    )
    return {
        "experts": result.get("experts", []),
        "expert_reasoning": result.get("reasoning", ""),
        "current_expert_index": 0,
    }


def expert_speak_node(state: SandboxState) -> dict:
    """当前专家发言（根据 current_expert_index 确定是哪位专家）"""
    experts = state["experts"]
    idx = state["current_expert_index"]
    current_round = state["current_round"]

    if idx >= len(experts):
        return {}

    expert = experts[idx]

    response = get_expert_response(
        expert=expert,
        trigger_description=state["trigger_description"],
        debate_history=state["debate_history"],
        equipment_context=state.get("equipment_context", ""),
        debate_framing=state.get("debate_framing", ""),
        current_round=current_round,
        all_experts=experts,
    )

    new_entry = {
        "role": expert["id"],
        "expert_id": expert["id"],
        "expert_name": expert["name"],
        "icon": expert.get("icon", "🤖"),
        "content": response,
        "round": current_round,
    }

    return {
        "debate_history": [new_entry],
        "current_expert_index": idx + 1,
    }


def detect_conflict_node(state: SandboxState) -> dict:
    """冲突检测节点"""
    current_round = state["current_round"]
    experts = state["experts"]
    conflict_result = detect_conflict(state["debate_history"], current_round, experts)

    deadlock = is_deadlock(conflict_result, current_round)
    consensus = is_consensus(conflict_result)

    update = {
        "conflict_points": conflict_result.get("conflict_points", []),
        "conflict_severity": conflict_result.get("overall_severity", 0.5),
        "conflict_trend": conflict_result.get("trend", "stable"),
        "deadlock_detected": deadlock,
        "consensus_reached": consensus,
    }

    if deadlock:
        update["deadlock_alert"] = format_deadlock_alert(conflict_result, state["debate_history"])
    elif consensus:
        update["final_recommendation"] = format_consensus(conflict_result)

    return update


def synthesize_node(state: SandboxState) -> dict:
    """共识达成，综合输出最终方案"""
    experts = state["experts"]

    # Get last entry from each expert
    last_entries = {}
    for entry in reversed(state["debate_history"]):
        eid = entry.get("expert_id", entry["role"])
        if eid not in last_entries:
            last_entries[eid] = entry
        if len(last_entries) >= len(experts):
            break

    recommendation = f"# 共识方案（经{state['current_round']}轮辩论达成）\n\n"
    recommendation += f"**冲突程度**: {state['conflict_severity']:.1%}\n"
    recommendation += f"**参与专家**: {', '.join(e['icon'] + e['name'] for e in experts)}\n\n"

    for expert in experts:
        entry = last_entries.get(expert["id"])
        if entry:
            recommendation += f"## {expert['icon']} {expert['name']}（{expert['title']}）最终意见\n{entry['content']}\n\n"

    return {"final_recommendation": recommendation}


def deadlock_alert_node(state: SandboxState) -> dict:
    """死锁告警节点"""
    if not state.get("deadlock_alert"):
        experts = state["experts"]
        alert = f"# !! 死锁告警 - 需要人工介入 !!\n\n"
        alert += f"**原因**: 经过{state['current_round']}轮辩论，{len(experts)}位专家未能达成共识\n"
        alert += f"**冲突严重程度**: {state['conflict_severity']:.1%}\n"
        alert += f"**冲突趋势**: {state.get('conflict_trend', 'stable')}\n"
        alert += f"**参与专家**: {', '.join(e['icon'] + e['name'] for e in experts)}\n\n"

        conflict_points = state.get("conflict_points", [])
        if conflict_points:
            alert += "## 矛盾焦点\n\n"
            for cp in conflict_points:
                if isinstance(cp, dict):
                    alert += f"### {cp.get('variable', '未知变量')}（分歧度: {cp.get('gap_severity', 0):.1%}）\n"
                    for key, val in cp.items():
                        if key.endswith("_position") and val:
                            expert_label = key.replace("_position", "")
                            alert += f"- **{expert_label}**: {val}\n"
                    alert += "\n"

        alert += "---\n**系统建议**: 请人类专家综合评估后做出最终决断。\n"
        return {"deadlock_alert": alert}
    return {}


def route_after_expert(state: SandboxState) -> str:
    """专家发言后的路由：还有专家没发言 → 继续；全部发完 → 检测冲突"""
    if state["current_expert_index"] < len(state["experts"]):
        return "next_expert"
    return "all_spoke"


def route_after_conflict(state: SandboxState) -> str:
    """冲突检测后的路由：继续辩论 / 达成共识 / 死锁告警"""
    if state["deadlock_detected"]:
        return "deadlock"
    if state["consensus_reached"]:
        return "consensus"
    if state["current_round"] >= state["max_rounds"]:
        return "deadlock"
    return "continue_debate"


def increment_round(state: SandboxState) -> dict:
    """进入下一轮辩论：轮次+1，专家索引重置"""
    return {
        "current_round": state["current_round"] + 1,
        "current_expert_index": 0,
    }


def build_graph():
    """构建并编译 LangGraph 状态图"""
    workflow = StateGraph(SandboxState)

    # Add nodes
    workflow.add_node("parse_input", parse_input_node)
    workflow.add_node("retrieve_knowledge", retrieve_knowledge_node)
    workflow.add_node("plan_experts", plan_experts_node)
    workflow.add_node("expert_speak", expert_speak_node)
    workflow.add_node("detect_conflict", detect_conflict_node)
    workflow.add_node("increment_round", increment_round)
    workflow.add_node("synthesize", synthesize_node)
    workflow.add_node("deadlock_alert", deadlock_alert_node)

    # Set entry point
    workflow.set_entry_point("parse_input")

    # Linear: parse → retrieve → plan_experts → first expert speaks
    workflow.add_edge("parse_input", "retrieve_knowledge")
    workflow.add_edge("retrieve_knowledge", "plan_experts")
    workflow.add_edge("plan_experts", "expert_speak")

    # After each expert speaks: more experts? → loop; all done? → conflict check
    workflow.add_conditional_edges(
        "expert_speak",
        route_after_expert,
        {
            "next_expert": "expert_speak",
            "all_spoke": "detect_conflict",
        },
    )

    # After conflict detection: continue / consensus / deadlock
    workflow.add_conditional_edges(
        "detect_conflict",
        route_after_conflict,
        {
            "continue_debate": "increment_round",
            "consensus": "synthesize",
            "deadlock": "deadlock_alert",
        },
    )

    # Loop back after incrementing round
    workflow.add_edge("increment_round", "expert_speak")

    # Terminal nodes
    workflow.add_edge("synthesize", END)
    workflow.add_edge("deadlock_alert", END)

    return workflow.compile()
