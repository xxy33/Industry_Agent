"""
Neo4j节点写入器
使用MERGE语句实现幂等写入（避免重复插入）

节点类型（一期）：
- PhysicalDevice（设备节点）
- SensorData（传感器节点）
- OperationRule（操作规则节点）

每个节点必须包含：
- id：唯一标识符
- name：节点名称
- source_file：来源文件路径
- 其他属性（根据节点类型）
"""

from neo4j import GraphDatabase
from typing import List, Dict


def write_physical_device(driver, device_node: Dict):
    """
    写入单个PhysicalDevice节点

    参数：
        driver: Neo4j driver对象
        device_node: 设备节点字典，包含id, name, device_type, source_file等属性
    """
    with driver.session() as session:
        session.run("""
            MERGE (n:PhysicalDevice {id: $id})
            SET n.name = $name,
                n.device_type = $device_type,
                n.source_file = $source_file
        """, {
            "id": device_node.get("id") or device_node.get("device_id"),
            "name": device_node.get("name") or device_node.get("device_name"),
            "device_type": device_node.get("device_type", ""),
            "source_file": device_node.get("source_file", ""),
        })


def write_sensor_data(driver, sensor_node: Dict):
    """
    写入单个SensorData节点

    参数：
        driver: Neo4j driver对象
        sensor_node: 传感器节点字典，包含id, name, full_col_name, unit, var_type, source_file等属性
    """
    with driver.session() as session:
        session.run("""
            MERGE (n:SensorData {id: $id})
            SET n.name = $name,
                n.full_col_name = $full_col_name,
                n.unit = $unit,
                n.var_type = $var_type,
                n.position = $position,
                n.metric_name = $metric_name,
                n.source_file = $source_file
        """, {
            "id": sensor_node.get("id") or sensor_node.get("sensor_id"),
            "name": sensor_node.get("name") or sensor_node.get("sensor_name"),
            "full_col_name": sensor_node.get("full_col_name", ""),
            "unit": sensor_node.get("unit", ""),
            "var_type": sensor_node.get("var_type", ""),
            "position": sensor_node.get("position", ""),
            "metric_name": sensor_node.get("metric_name", ""),
            "source_file": sensor_node.get("source_file", ""),
        })


def write_operation_rule(driver, rule_node: Dict):
    """
    写入单个OperationRule节点

    参数：
        driver: Neo4j driver对象
        rule_node: 规则节点字典，包含id, name, rule_type, content, numeric_value, numeric_op, numeric_unit, source_file, source_text等属性
    """
    with driver.session() as session:
        # 准备参数（处理可能的None值）
        params = {
            "id": rule_node["rule_id"],
            "name": rule_node["name"],
            "rule_type": rule_node["rule_type"],
            "content": rule_node["content"],
            "source_file": rule_node["source_file"],
            "source_text": rule_node.get("source_text", "")
        }

        # 只有在有数值时才设置数值属性
        if rule_node.get("numeric_value") is not None:
            params["numeric_value"] = rule_node["numeric_value"]
            params["numeric_op"] = rule_node.get("numeric_op", "")
            params["numeric_unit"] = rule_node.get("numeric_unit", "")

        # 使用动态SET语句（根据参数是否存在）
        session.run("""
            MERGE (n:OperationRule {id: $id})
            SET n.name = $name,
                n.rule_type = $rule_type,
                n.content = $content,
                n.source_file = $source_file,
                n.source_text = $source_text
        """, params)

        # 如果有数值属性，单独设置
        if "numeric_value" in params:
            session.run("""
                MATCH (n:OperationRule {id: $id})
                SET n.numeric_value = $numeric_value,
                    n.numeric_op = $numeric_op,
                    n.numeric_unit = $numeric_unit
            """, id=params["id"], numeric_value=params["numeric_value"],
                 numeric_op=params.get("numeric_op", ""), numeric_unit=params.get("numeric_unit", ""))


def write_nodes_batch(driver, nodes: List[Dict], node_type: str):
    """
    批量写入节点（提高效率）

    参数：
        driver: Neo4j driver对象
        nodes: 节点列表
        node_type: 节点类型（PhysicalDevice/SensorData/OperationRule）
    """
    print(f"批量写入{node_type}节点: {len(nodes)}个")

    # 根据节点类型选择写入函数
    if node_type == "PhysicalDevice":
        write_func = write_physical_device
    elif node_type == "SensorData":
        write_func = write_sensor_data
    elif node_type == "OperationRule":
        write_func = write_operation_rule
    else:
        raise ValueError(f"未知节点类型: {node_type}")

    # 批量写入
    for i, node in enumerate(nodes):
        if i % 50 == 0:
            print(f"  进度: {i}/{len(nodes)}")
        write_func(driver, node)

    print(f"  完成: {len(nodes)}个节点")


# 测试用例
if __name__ == "__main__":
    from config import NEO4J_URI, NEO4J_USER, NEO4J_PASSWORD

    driver = GraphDatabase.driver(NEO4J_URI, auth=(NEO4J_USER, NEO4J_PASSWORD))

    try:
        # 测试写入设备节点
        test_device = {
            "id": "8#炉炉膛",
            "name": "8#炉炉膛",
            "device_type": "炉本体",
            "source_file": "test.csv"
        }

        write_physical_device(driver, test_device)
        print("设备节点写入成功")

    finally:
        driver.close()