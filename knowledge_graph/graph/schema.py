"""
Neo4j图数据库Schema定义
创建约束（CONSTRAINT）和全文索引（FULLTEXT INDEX）

节点约束（一期）：
- PhysicalDevice：id唯一
- SensorData：id唯一
- OperationRule：id唯一

全文索引（支持关键词搜索）：
- device_name_ft：设备名称全文索引
- sensor_name_ft：传感器名称全文索引
- rule_content_ft：规则内容全文索引

二期扩展：
- AcademicPaper节点约束和全文索引
"""

from neo4j import GraphDatabase


def create_schema(driver):
    """
    创建Neo4j约束和全文索引

    参数：
        driver: Neo4j driver对象
    """
    with driver.session() as session:
        # 创建节点唯一性约束（自动创建索引）
        print("创建节点约束...")

        # PhysicalDevice约束
        session.run("""
            CREATE CONSTRAINT device_id IF NOT EXISTS
            FOR (n:PhysicalDevice) REQUIRE n.id IS UNIQUE
        """)

        # SensorData约束
        session.run("""
            CREATE CONSTRAINT sensor_id IF NOT EXISTS
            FOR (n:SensorData) REQUIRE n.id IS UNIQUE
        """)

        # OperationRule约束
        session.run("""
            CREATE CONSTRAINT rule_id IF NOT EXISTS
            FOR (n:OperationRule) REQUIRE n.id IS UNIQUE
        """)

        print("节点约束创建完成")

        # 创建全文索引（用于关键词搜索）
        print("创建全文索引...")

        # 设备名称全文索引
        session.run("""
            CREATE FULLTEXT INDEX device_name_ft IF NOT EXISTS
            FOR (n:PhysicalDevice) ON EACH [n.name]
        """)

        # 传感器名称全文索引
        session.run("""
            CREATE FULLTEXT INDEX sensor_name_ft IF NOT EXISTS
            FOR (n:SensorData) ON EACH [n.name, n.full_col_name]
        """)

        # 规则内容全文索引
        session.run("""
            CREATE FULLTEXT INDEX rule_content_ft IF NOT EXISTS
            FOR (n:OperationRule) ON EACH [n.name, n.content, n.source_text]
        """)

        print("全文索引创建完成")


def drop_schema(driver):
    """
    删除所有约束和索引（用于重置数据库）

    参数：
        driver: Neo4j driver对象
    """
    with driver.session() as session:
        print("删除约束和索引...")

        # 删除约束
        session.run("DROP CONSTRAINT device_id IF EXISTS")
        session.run("DROP CONSTRAINT sensor_id IF EXISTS")
        session.run("DROP CONSTRAINT rule_id IF EXISTS")

        # 删除全文索引
        session.run("DROP INDEX device_name_ft IF EXISTS")
        session.run("DROP INDEX sensor_name_ft IF EXISTS")
        session.run("DROP INDEX rule_content_ft IF EXISTS")

        print("约束和索引删除完成")


def clear_database(driver):
    """
    清空数据库（删除所有节点和关系）

    参数：
        driver: Neo4j driver对象
    """
    with driver.session() as session:
        print("清空数据库...")
        session.run("MATCH (n) DETACH DELETE n")
        print("数据库已清空")


# 测试用例
if __name__ == "__main__":
    from config import NEO4J_URI, NEO4J_USER, NEO4J_PASSWORD

    driver = GraphDatabase.driver(NEO4J_URI, auth=(NEO4J_USER, NEO4J_PASSWORD))

    try:
        # 测试创建schema
        create_schema(driver)

        print("\nSchema创建成功")

    finally:
        driver.close()