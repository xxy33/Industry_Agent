"""
工业知识图谱可视化系统 - Streamlit主应用

功能：
1. 关键词搜索节点
2. pyvis图谱可视化
3. 节点详情展示（包含source_file和source_text）
4. 防幻觉：所有节点和关系都能追溯到原文证据

布局：
- 侧边栏：搜索框 + 节点类型过滤
- 主区域：候选节点表格 → 点击 → pyvis图 + 节点详情面板
"""

import streamlit as st
import streamlit.components.v1 as components
from pyvis.network import Network
import tempfile
import os

import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent))

from config import NEO4J_URI, NEO4J_USER, NEO4J_PASSWORD
from app.neo4j_client import Neo4jClient


def render_graph_pyvis(subgraph: dict) -> str:
    """
    使用pyvis渲染子图为HTML

    参数：
        subgraph: 子图数据，包含nodes和relationships

    返回：
        HTML文件路径
    """
    # 创建pyvis网络
    net = Network(height="600px", width="100%", directed=True, notebook=False)

    # 节点颜色映射
    color_map = {
        "PhysicalDevice": "#4A90E2",  # 蓝色方块
        "SensorData": "#7ED321",      # 绿色圆点
        "OperationRule": "#F5A623"    # 橙色菱形
    }

    # 添加节点
    for node in subgraph["nodes"]:
        node_type = node["type"]
        color = color_map.get(node_type, "#999999")

        # 节点标题显示所有属性
        title = f"类型: {node_type}\n"
        for key, value in node["properties"].items():
            if value:
                title += f"{key}: {value}\n"

        net.add_node(
            node["id"],
            label=node["name"],
            title=title,
            color=color,
            shape="box" if node_type == "PhysicalDevice" else "dot"
        )

    # 添加关系
    for rel in subgraph["relationships"]:
        net.add_edge(
            rel["from_id"],
            rel["to_id"],
            label=rel["rel_type"],
            title=rel["rel_type"],
            arrows="to"
        )

    # 保存为临时HTML文件
    temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".html", mode="w", encoding="utf-8")
    net.save_graph(temp_file.name)
    temp_file.close()

    return temp_file.name


def display_node_detail(node: dict):
    """
    显示节点详情面板

    参数：
        node: 节点详情字典
    """
    st.subheader(f"节点详情：{node['name']}")
    st.write(f"**类型**: {node['type']}")
    st.write(f"**ID**: {node['id']}")

    # 显示所有属性
    st.write("**属性**:")
    properties = node["properties"]
    for key, value in properties.items():
        if key not in ["id", "name"] and value:
            st.write(f"- {key}: {value}")

    # 显示来源证据（防幻觉核心）
    if "source_file" in properties:
        st.success(f"**来源文件**: `{properties['source_file']}`")

    if "source_text" in properties and properties["source_text"]:
        st.info(f"**原文片段**:\n\n{properties['source_text']}")


def main():
    """
    Streamlit主应用
    """
    st.set_page_config(page_title="工业知识图谱", layout="wide")

    st.title("工业知识图谱可视化系统")
    st.markdown("---")

    # 初始化Neo4j客户端
    @st.cache_resource
    def get_neo4j_client():
        return Neo4jClient(NEO4J_URI, NEO4J_USER, NEO4J_PASSWORD)

    client = get_neo4j_client()

    # 侧边栏：搜索框和过滤
    st.sidebar.header("搜索节点")
    keyword = st.sidebar.text_input("输入关键词", value="8#炉")

    node_type_filter = st.sidebar.selectbox(
        "节点类型",
        ["全部", "PhysicalDevice", "SensorData", "OperationRule"]
    )

    limit = st.sidebar.slider("结果数量", 5, 50, 20)

    # 搜索按钮
    if st.sidebar.button("搜索"):
        st.session_state["search_results"] = client.search_nodes(
            keyword,
            node_type=None if node_type_filter == "全部" else node_type_filter,
            limit=limit
        )

    # 显示搜索结果
    if "search_results" in st.session_state and st.session_state["search_results"]:
        results = st.session_state["search_results"]

        st.subheader(f"搜索结果：{len(results)}个节点")

        # 创建结果表格
        for i, node in enumerate(results):
            col1, col2, col3 = st.columns([3, 2, 1])

            with col1:
                st.write(f"**{node['name']}**")
            with col2:
                st.write(f"{node['type']}")
            with col3:
                if st.button("查看", key=f"view_{i}"):
                    st.session_state["selected_node_id"] = node["id"]
                    st.session_state["selected_node"] = node

        st.markdown("---")

    # 显示选中节点的子图和详情
    if "selected_node_id" in st.session_state:
        node_id = st.session_state["selected_node_id"]

        # 获取子图
        subgraph = client.get_subgraph(node_id, hops=1)

        if subgraph["nodes"]:
            col_left, col_right = st.columns([2, 1])

            with col_left:
                st.subheader("图谱可视化（1-hop邻居）")
                # 渲染pyvis图谱
                html_file = render_graph_pyvis(subgraph)

                # 读取HTML并显示
                with open(html_file, "r", encoding="utf-8") as f:
                    html_content = f.read()

                components.html(html_content, height=600, scrolling=True)

                # 清理临时文件
                os.unlink(html_file)

            with col_right:
                # 显示节点详情
                if "selected_node" in st.session_state:
                    display_node_detail(st.session_state["selected_node"])

    # 说明文字
    st.sidebar.markdown("---")
    st.sidebar.markdown("""
    **使用说明**:
    1. 输入关键词搜索节点（如"8#炉"、"炉温"、"850"）
    2. 点击"查看"按钮查看节点子图
    3. 点击图谱节点查看详情
    4. 每个节点都显示来源文件和原文证据

    **节点颜色**:
    - 🔵 蓝色方块：物理设备
    - 🟢 绿色圆点：传感器数据
    - 🟠 橙色菱形：操作规则
    """)


if __name__ == "__main__":
    main()