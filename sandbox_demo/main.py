"""Gradio 前端入口 — 垃圾焚烧发电厂智能体辩论沙盘推演系统"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

import gradio as gr
from sandbox_demo.graph import build_graph
from sandbox_demo.triggers.anomaly import DEMO_SCENARIOS, DEMO_SCENARIOS_REQUIREMENT
from sandbox_demo.knowledge.mock_graph import get_neo4j_status

app = build_graph()


def run_debate(trigger_input: str, trigger_type: str, max_rounds: int):
    """运行辩论流程，yield 每一步的更新到 4 个 Tab"""
    if not trigger_input.strip():
        yield "", "", "", "", ""
        return

    initial_state = {
        "trigger_type": "anomaly" if trigger_type == "异常信号" else "requirement",
        "trigger_description": trigger_input,
        "debate_framing": "",
        "current_data": {},
        "retrieved_cases": [],
        "retrieved_rules": [],
        "equipment_context": "",
        "experts": [],
        "expert_reasoning": "",
        "current_expert_index": 0,
        "debate_history": [],
        "current_round": 1,
        "max_rounds": max_rounds,
        "conflict_points": [],
        "conflict_severity": 0.0,
        "conflict_trend": "stable",
        "deadlock_detected": False,
        "consensus_reached": False,
        "final_recommendation": "",
        "deadlock_alert": "",
    }

    debate_display = ""
    status = "正在初始化..."
    result_display = ""
    knowledge_display = ""
    experts_display = ""

    # Neo4j status header
    neo4j_status = get_neo4j_status()
    if neo4j_status["connected"]:
        kg_header = f"### 数据源状态\nNeo4j: **已连接** {neo4j_status['uri']} ({neo4j_status['node_count']}个节点)\n\n---\n\n"
    else:
        kg_header = f"### 数据源状态\nNeo4j: **离线** — 使用本地 fallback\n\n---\n\n"
    knowledge_display = kg_header + "*正在检索知识图谱...*"

    yield debate_display, status, result_display, knowledge_display, experts_display

    for event in app.stream(initial_state, stream_mode="updates"):
        for node_name, node_output in event.items():
            if node_name == "parse_input":
                status = "正在解析输入..."

            elif node_name == "retrieve_knowledge":
                eq_ctx = node_output.get("equipment_context", "")
                status = "知识检索完成，正在规划专家团队..."
                if eq_ctx:
                    knowledge_display = kg_header + f"### 检索结果\n\n{eq_ctx}"

            elif node_name == "plan_experts":
                experts = node_output.get("experts", [])
                reasoning = node_output.get("expert_reasoning", "")
                status = f"专家团队已规划（{len(experts)}位专家），开始辩论..."
                experts_display = _format_experts_display(experts, reasoning)

            elif node_name == "expert_speak":
                new_entries = node_output.get("debate_history", [])
                for entry in new_entries:
                    icon = entry.get("icon", "🤖")
                    name = entry.get("expert_name", "专家")
                    r = entry["round"]
                    debate_display += f"\n\n---\n## {icon} {name}（第{r}轮）\n\n{entry['content']}"
                    status = f"第{r}轮 — {icon} {name} 已发言..."

            elif node_name == "detect_conflict":
                severity = node_output.get("conflict_severity", 0)
                trend = node_output.get("conflict_trend", "stable")
                trend_label = {"escalating": "升级", "stable": "持平", "converging": "收敛"}.get(trend, trend)
                status = f"冲突评估 — 严重度: {severity:.0%}, 趋势: {trend_label}"

                dl_alert = node_output.get("deadlock_alert", "")
                if node_output.get("deadlock_detected"):
                    status = "⛔ 检测到死锁！需要人工介入"
                    if dl_alert:
                        result_display = dl_alert
                elif node_output.get("consensus_reached"):
                    status = "✅ 双方已接近共识！"

            elif node_name == "synthesize":
                recommendation = node_output.get("final_recommendation", "")
                if recommendation:
                    result_display = recommendation
                status = "✅ 辩论结束 — 共识达成"

            elif node_name == "deadlock_alert":
                dl = node_output.get("deadlock_alert", "")
                if dl:
                    result_display = dl
                status = "⛔ 辩论结束 — 死锁告警，需要人工介入"

            yield debate_display, status, result_display, knowledge_display, experts_display

    yield debate_display, status, result_display, knowledge_display, experts_display


def _format_experts_display(experts: list, reasoning: str) -> str:
    """格式化专家团队展示（简洁卡片 + 可展开的完整 persona）"""
    if not experts:
        return "*专家团队尚未生成*"

    parts = []
    parts.append(f"### 专家团队（{len(experts)}位）\n")
    if reasoning:
        parts.append(f"> {reasoning}\n")

    for i, expert in enumerate(experts):
        icon = expert.get("icon", "🤖")
        name = expert.get("name", f"专家{i+1}")
        title = expert.get("title", "")
        domain = expert.get("domain", "")
        stance = expert.get("stance_summary", "")
        persona = expert.get("persona", "")

        # Compact card
        parts.append(f"---\n#### {icon} {name}")
        parts.append(f"**职称**: {title}")
        parts.append(f"**负责领域**: {domain}")
        parts.append(f"**核心立场**: {stance}\n")

        # Full persona in collapsible details
        if persona:
            parts.append(f"<details>\n<summary>查看完整 System Prompt（点击展开）</summary>\n\n{persona}\n\n</details>\n")

    return "\n".join(parts)


def load_demo_scenario(scenario_name, trigger_type):
    if trigger_type == "异常信号":
        return DEMO_SCENARIOS.get(scenario_name, "")
    else:
        return DEMO_SCENARIOS_REQUIREMENT.get(scenario_name, "")


def on_trigger_type_change(trigger_type):
    if trigger_type == "异常信号":
        return gr.Dropdown(choices=list(DEMO_SCENARIOS.keys()), value=None)
    else:
        return gr.Dropdown(choices=list(DEMO_SCENARIOS_REQUIREMENT.keys()), value=None)


def _get_initial_knowledge_display() -> str:
    status = get_neo4j_status()
    if status["connected"]:
        return (
            f"### 数据源状态\n"
            f"Neo4j: **已连接** {status['uri']} ({status['node_count']}个节点)\n\n"
            f"开始推演后，此处将展示从知识图谱中检索到的关联设备和操作法则。"
        )
    else:
        return (
            f"### 数据源状态\n"
            f"Neo4j: **离线** — 将使用本地 fallback 数据\n\n"
            f"开始推演后，此处将展示检索到的设备信息和操作法则。"
        )


# ===================== Gradio UI =====================

with gr.Blocks(title="垃圾焚烧发电厂 - 智能体辩论沙盘") as demo:
    gr.Markdown(
        "# 垃圾焚烧发电厂 — 智能体辩论沙盘推演系统\n"
        "系统根据知识图谱自动规划专家团队，多位虚拟专家进行多轮辩论，自动检测死锁并告警。"
    )

    with gr.Row():
        with gr.Column(scale=1):
            gr.Markdown("### 输入面板")

            trigger_type = gr.Radio(
                choices=["异常信号", "生产需求"],
                value="异常信号",
                label="触发类型",
                info="异常信号: 紧急处置 | 生产需求: 优化探讨",
            )

            demo_selector = gr.Dropdown(
                choices=list(DEMO_SCENARIOS.keys()),
                label="Demo场景（可选）",
                info="选择预设场景快速体验",
            )

            trigger_input = gr.Textbox(
                label="异常信号 / 生产需求",
                placeholder="例如：炉温骤降至830度，料层堆积严重，蒸汽流量仅58 t/h",
                lines=8,
            )

            max_rounds = gr.Slider(
                minimum=1, maximum=8, value=3, step=1,
                label="最大辩论轮次",
            )

            run_btn = gr.Button("开始推演", variant="primary", size="lg")
            status_display = gr.Markdown("等待输入...")

        with gr.Column(scale=2):
            with gr.Tab("专家团队"):
                experts_output = gr.Markdown(
                    "*开始推演后，系统将根据知识图谱自动规划专家团队。*",
                )

            with gr.Tab("辩论过程"):
                debate_output = gr.Markdown(
                    "辩论尚未开始。请在左侧输入异常信号或选择Demo场景后点击「开始推演」。",
                )

            with gr.Tab("知识图谱检索"):
                knowledge_output = gr.Markdown(
                    _get_initial_knowledge_display(),
                )

            with gr.Tab("推演结果"):
                result_output = gr.Markdown(
                    "等待辩论完成...",
                )

    # Event handlers
    trigger_type.change(
        fn=on_trigger_type_change,
        inputs=[trigger_type],
        outputs=[demo_selector],
    )

    demo_selector.change(
        fn=load_demo_scenario,
        inputs=[demo_selector, trigger_type],
        outputs=[trigger_input],
    )

    run_btn.click(
        fn=run_debate,
        inputs=[trigger_input, trigger_type, max_rounds],
        outputs=[debate_output, status_display, result_output, knowledge_output, experts_output],
    )


if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=7860, theme=gr.themes.Soft())
