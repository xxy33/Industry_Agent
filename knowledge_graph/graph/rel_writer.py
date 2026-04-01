"""
Neo4j关系写入器
使用MERGE语句实现幂等写入（避免重复插入）

关系类型（一期）：
- HAS_SENSOR：PhysicalDevice → SensorData（设备挂载传感器）
- UPSTREAM_OF：PhysicalDevice → PhysicalDevice（上下游设备）
- GOVERNS：OperationRule → SensorData（规则约束传感器）
- APPLIES_TO：OperationRule → PhysicalDevice（规则适用于设备）
- ADJUSTS：OperationRule → PhysicalDevice（策略调节设备）

二期扩展：
- REFERENCES：AcademicPaper → OperationRule（论文支撑规则）
"""

from neo4j import GraphDatabase
from typing import List, Dict


def write_has_sensor_relation(driver, relation: Dict):
    """
    写入HAS_SENSOR关系：设备→传感器

    参数：
        driver: Neo4j driver对象
        relation: 关系字典，包含from_id（设备id）, to_id（传感器id）
    """
    with driver.session() as session:
        session.run("""
            MATCH (d:PhysicalDevice {id: $from_id})
            MATCH (s:SensorData {id: $to_id})
            MERGE (d)-[r:HAS_SENSOR]->(s)
        """, relation)


def write_upstream_relation(driver, relation: Dict):
    """
    写入UPSTREAM_OF关系：设备→设备（上下游）

    参数：
        driver: Neo4j driver对象
        relation: 关系字典，包含from_id, to_id, flow_type（物料流/烟气流/风流等）
    """
    with driver.session() as session:
        session.run("""
            MATCH (d1:PhysicalDevice {id: $from_id})
            MATCH (d2:PhysicalDevice {id: $to_id})
            MERGE (d1)-[r:UPSTREAM_OF]->(d2)
            SET r.flow_type = $flow_type
        """, relation)


def write_governs_relation(driver, relation: Dict):
    """
    写入GOVERNS关系：规则→传感器

    参数：
        driver: Neo4j driver对象
        relation: 关系字典，包含from_id（规则id）, to_id（传感器id）
    """
    with driver.session() as session:
        session.run("""
            MATCH (r:OperationRule {id: $from_id})
            MATCH (s:SensorData {id: $to_id})
            MERGE (r)-[rel:GOVERNS]->(s)
        """, relation)


def write_applies_to_relation(driver, relation: Dict):
    """
    写入APPLIES_TO关系：规则→设备

    参数：
        driver: Neo4j driver对象
        relation: 关系字典，包含from_id（规则id）, to_id（设备id）
    """
    with driver.session() as session:
        session.run("""
            MATCH (r:OperationRule {id: $from_id})
            MATCH (d:PhysicalDevice {id: $to_id})
            MERGE (r)-[rel:APPLIES_TO]->(d)
        """, relation)


def write_adjusts_relation(driver, relation: Dict):
    """
    写入ADJUSTS关系：策略→设备

    参数：
        driver: Neo4j driver对象
        relation: 关系字典，包含from_id（规则id）, to_id（设备id）
    """
    with driver.session() as session:
        session.run("""
            MATCH (r:OperationRule {id: $from_id})
            MATCH (d:PhysicalDevice {id: $to_id})
            MERGE (r)-[rel:ADJUSTS]->(d)
        """, relation)


def write_relation_batch(driver, relations: List[Dict], rel_type: str):
    """
    批量写入关系（提高效率）

    参数：
        driver: Neo4j driver对象
        relations: 关系列表
        rel_type: 关系类型（HAS_SENSOR/UPSTREAM_OF/GOVERNS/APPLIES_TO/ADJUSTS）
    """
    print(f"批量写入{rel_type}关系: {len(relations)}条")

    # 根据关系类型选择写入函数
    if rel_type == "HAS_SENSOR":
        write_func = write_has_sensor_relation
    elif rel_type == "UPSTREAM_OF":
        write_func = write_upstream_relation
    elif rel_type == "GOVERNS":
        write_func = write_governs_relation
    elif rel_type == "APPLIES_TO":
        write_func = write_applies_to_relation
    elif rel_type == "ADJUSTS":
        write_func = write_adjusts_relation
    else:
        raise ValueError(f"未知关系类型: {rel_type}")

    # 批量写入
    for i, relation in enumerate(relations):
        if i % 50 == 0:
            print(f"  进度: {i}/{len(relations)}")

        try:
            write_func(driver, relation)
        except Exception as e:
            print(f"  警告：关系写入失败 ({relation['from_id']} → {relation['to_id']}): {e}")

    print(f"  完成: {len(relations)}条关系")


def generate_operation_rule_relations(rule_nodes: List[Dict]) -> List[Dict]:
    """
    根据OperationRule节点生成GOVERNS/APPLIES_TO/ADJUSTS关系

    参数：
        rule_nodes: OperationRule节点列表

    返回：
        关系列表
    """
    relations = []

    for rule in rule_nodes:
        from_id = rule["rule_id"]

        # 如果规则有target_sensor，生成GOVERNS关系
        if rule.get("target_sensor"):
            relations.append({
                "from_id": from_id,
                "to_id": rule["target_sensor"],
                "rel_type": "GOVERNS"
            })

        # 如果规则有target_device，根据rule_type生成不同关系
        if rule.get("target_device"):
            target_device = rule["target_device"]

            # 调整记录和策略生成ADJUSTS关系
            if rule["rule_type"] in ["adjustment_action", "strategy"]:
                relations.append({
                    "from_id": from_id,
                    "to_id": target_device,
                    "rel_type": "ADJUSTS"
                })

            # 排放限值、运行要求、违规判定生成APPLIES_TO关系
            elif rule["rule_type"] in ["emission_limit", "operation_req", "violation_criterion"]:
                relations.append({
                    "from_id": from_id,
                    "to_id": target_device,
                    "rel_type": "APPLIES_TO"
                })

    return relations


# 测试用例
if __name__ == "__main__":
    from config import NEO4J_URI, NEO4J_USER, NEO4J_PASSWORD

    driver = GraphDatabase.driver(NEO4J_URI, auth=(NEO4J_USER, NEO4J_PASSWORD))

    try:
        # 测试写入HAS_SENSOR关系
        test_relation = {
            "from_id": "8#炉炉膛",
            "to_id": "8#炉炉膛上部温度"
        }

        write_has_sensor_relation(driver, test_relation)
        print("HAS_SENSOR关系写入成功")

    finally:
        driver.close()