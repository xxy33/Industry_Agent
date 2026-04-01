"""
知识图谱构建主入口
支持分阶段执行，通过--source参数控制导入内容

用法示例：
    python -m pipeline.build_graph --init-schema
    python -m pipeline.build_graph --source csv
    python -m pipeline.build_graph --source reports --limit 24
    python -m pipeline.build_graph --source standards
    python -m pipeline.build_graph --source policies
    python -m pipeline.build_graph --source topology
"""

import argparse
from neo4j import GraphDatabase

import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent))

from config import NEO4J_URI, NEO4J_USER, NEO4J_PASSWORD
from config import CSV_PATH, REPORT_PATH, STANDARD_PATH, POLICY_PATH

from graph.schema import create_schema, clear_database
from graph.node_writer import write_nodes_batch
from graph.rel_writer import write_relation_batch, generate_operation_rule_relations

from parsers.csv_parser import parse_all_csv_files
from parsers.report_parser import parse_all_reports
from parsers.standard_parser import parse_standard_file
from parsers.policy_parser import parse_policy_file
from graph.upstream_rules import generate_upstream_relations


def build_from_csv(driver, csv_dir: str = CSV_PATH):
    """
    从CSV文件导入设备节点和传感器节点

    参数：
        driver: Neo4j driver对象
        csv_dir: CSV文件目录路径
    """
    print("\n========== 从CSV导入设备和传感器 ==========")

    # 解析CSV表头
    device_nodes, sensor_nodes, has_sensor_relations = parse_all_csv_files(csv_dir)

    # 写入设备节点
    write_nodes_batch(driver, device_nodes, "PhysicalDevice")

    # 写入传感器节点
    write_nodes_batch(driver, sensor_nodes, "SensorData")

    # 写入HAS_SENSOR关系
    write_relation_batch(driver, has_sensor_relations, "HAS_SENSOR")

    print("CSV导入完成")


def build_from_reports(driver, report_dir: str = REPORT_PATH, limit: int = None):
    """
    从Markdown报告导入操作规则节点

    参数：
        driver: Neo4j driver对象
        report_dir: 报告目录路径
        limit: 限制解析数量（原型阶段用24）
    """
    print("\n========== 从报告导入操作规则 ==========")

    # 解析报告
    rule_nodes = parse_all_reports(report_dir, limit=limit)

    # 写入OperationRule节点
    write_nodes_batch(driver, rule_nodes, "OperationRule")

    # 生成GOVERNS/APPLIES_TO/ADJUSTS关系
    rule_relations = generate_operation_rule_relations(rule_nodes)

    # 分别写入不同类型的关系
    govers = [r for r in rule_relations if r["rel_type"] == "GOVERNS"]
    applies = [r for r in rule_relations if r["rel_type"] == "APPLIES_TO"]
    adjusts = [r for r in rule_relations if r["rel_type"] == "ADJUSTS"]

    if govers:
        write_relation_batch(driver, govers, "GOVERNS")
    if applies:
        write_relation_batch(driver, applies, "APPLIES_TO")
    if adjusts:
        write_relation_batch(driver, adjusts, "ADJUSTS")

    print("报告导入完成")


def build_from_standards(driver, standard_file: str = None):
    """
    从国家标准导入排放限值规则

    参数：
        driver: Neo4j driver对象
        standard_file: 标准文件路径（默认使用GB18485-2014）
    """
    print("\n========== 从标准文件导入排放限值 ==========")

    # 默认使用GB18485-2014
    if not standard_file:
        standard_file = f"{STANDARD_PATH}/GB 18485-2014  生活垃圾焚烧污染控制标准.md"

    # 解析标准文件
    rule_nodes = parse_standard_file(standard_file)

    # 写入OperationRule节点
    write_nodes_batch(driver, rule_nodes, "OperationRule")

    # 生成关系
    rule_relations = generate_operation_rule_relations(rule_nodes)

    # 写入关系
    govers = [r for r in rule_relations if r["rel_type"] == "GOVERNS"]
    applies = [r for r in rule_relations if r["rel_type"] == "APPLIES_TO"]

    if govers:
        write_relation_batch(driver, govers, "GOVERNS")
    if applies:
        write_relation_batch(driver, applies, "APPLIES_TO")

    print("标准文件导入完成")


def build_from_policies(driver, policy_file: str = None):
    """
    从政策文件导入违规判定规则

    参数：
        driver: Neo4j driver对象
        policy_file: 政策文件路径（默认使用自动监测数据应用管理规定）
    """
    print("\n========== 从政策文件导入违规判定 ==========")

    # 默认使用自动监测数据应用管理规定
    if not policy_file:
        policy_file = f"{POLICY_PATH}/生活垃圾焚烧发电厂自动监测数据应用管理规定.md"

    # 解析政策文件
    rule_nodes = parse_policy_file(policy_file)

    # 写入OperationRule节点
    write_nodes_batch(driver, rule_nodes, "OperationRule")

    # 生成关系
    rule_relations = generate_operation_rule_relations(rule_nodes)

    # 写入关系
    applies = [r for r in rule_relations if r["rel_type"] == "APPLIES_TO"]
    if applies:
        write_relation_batch(driver, applies, "APPLIES_TO")

    print("政策文件导入完成")


def build_topology(driver):
    """
    补充硬编码的上下游拓扑关系

    参数：
        driver: Neo4j driver对象
    """
    print("\n========== 补充上下游拓扑关系 ==========")

    # 生成UPSTREAM_OF关系
    upstream_relations = generate_upstream_relations()

    # 写入关系
    write_relation_batch(driver, upstream_relations, "UPSTREAM_OF")

    print("拓扑关系导入完成")


def main():
    """
    主入口：解析命令行参数，执行导入流程
    """
    parser = argparse.ArgumentParser(description="工业知识图谱构建工具")

    parser.add_argument("--init-schema", action="store_true",
                       help="初始化Neo4j Schema（创建约束和索引）")

    parser.add_argument("--clear", action="store_true",
                       help="清空数据库（谨慎使用）")

    parser.add_argument("--source", type=str,
                       choices=["csv", "reports", "standards", "policies", "topology"],
                       help="指定导入数据源")

    parser.add_argument("--limit", type=int,
                       help="限制导入数量（用于原型阶段测试）")

    parser.add_argument("--file", type=str,
                       help="指定单个文件路径（用于调试）")

    args = parser.parse_args()

    # 连接Neo4j
    print(f"连接Neo4j: {NEO4J_URI}")
    driver = GraphDatabase.driver(NEO4J_URI, auth=(NEO4J_USER, NEO4J_PASSWORD))

    try:
        # 初始化Schema
        if args.init_schema:
            create_schema(driver)
            return

        # 清空数据库
        if args.clear:
            confirm = input("确认要清空数据库吗？(yes/no): ")
            if confirm.lower() == "yes":
                clear_database(driver)
            return

        # 根据source参数执行导入
        if args.source == "csv":
            build_from_csv(driver)

        elif args.source == "reports":
            limit = args.limit or 24  # 默认24份报告
            build_from_reports(driver, limit=limit)

        elif args.source == "standards":
            standard_file = args.file
            build_from_standards(driver, standard_file)

        elif args.source == "policies":
            policy_file = args.file
            build_from_policies(driver, policy_file)

        elif args.source == "topology":
            build_topology(driver)

        else:
            parser.print_help()

    finally:
        driver.close()
        print("\n数据库连接已关闭")


if __name__ == "__main__":
    main()