"""
Neo4j查询客户端
封装全文搜索和N跳邻居查询

核心功能：
1. search_nodes：全文搜索节点（基于关键词）
2. get_node_by_id：根据ID获取节点详情
3. get_subgraph：获取节点的N跳邻居子图
"""

from neo4j import GraphDatabase
from typing import List, Dict, Optional


class Neo4jClient:
    """
    Neo4j查询客户端类
    """

    def __init__(self, uri: str, user: str, password: str):
        """
        初始化Neo4j客户端

        参数：
            uri: Neo4j连接URI（如bolt://localhost:7687）
            user: 用户名
            password: 密码
        """
        self.driver = GraphDatabase.driver(uri, auth=(user, password))

    def close(self):
        """
        关闭数据库连接
        """
        self.driver.close()

    def search_nodes(self, keyword: str, node_type: Optional[str] = None, limit: int = 20) -> List[Dict]:
        """
        全文搜索节点

        参数：
            keyword: 搜索关键词
            node_type: 节点类型过滤（PhysicalDevice/SensorData/OperationRule）
            limit: 返回结果数量限制

        返回：
            节点列表，每个节点包含id, name, type, labels等属性
        """
        with self.driver.session() as session:
            # 根据节点类型选择全文索引
            if node_type == "PhysicalDevice":
                index_name = "device_name_ft"
            elif node_type == "SensorData":
                index_name = "sensor_name_ft"
            elif node_type == "OperationRule":
                index_name = "rule_content_ft"
            else:
                # 搜索所有类型
                index_name = None

            results = []

            if index_name:
                # 搜索指定类型
                query = f"""
                    CALL db.index.fulltext.queryNodes('{index_name}', $keyword)
                    YIELD node, score
                    RETURN node.id as id, node.name as name,
                           labels(node)[0] as type, node as properties, score
                    LIMIT {limit}
                """
                records = session.run(query, keyword=keyword)
                for record in records:
                    results.append({
                        "id": record["id"],
                        "name": record["name"],
                        "type": record["type"],
                        "properties": dict(record["properties"]),
                        "score": record["score"]
                    })
            else:
                # 搜索所有类型（合并三个全文索引）
                for idx_name in ["device_name_ft", "sensor_name_ft", "rule_content_ft"]:
                    query = f"""
                        CALL db.index.fulltext.queryNodes('{idx_name}', $keyword)
                        YIELD node, score
                        RETURN node.id as id, node.name as name,
                               labels(node)[0] as type, node as properties, score
                        LIMIT {limit}
                    """
                    records = session.run(query, keyword=keyword)
                    for record in records:
                        results.append({
                            "id": record["id"],
                            "name": record["name"],
                            "type": record["type"],
                            "properties": dict(record["properties"]),
                            "score": record["score"]
                        })

                # 按分数排序并去重
                results = sorted(results, key=lambda x: x["score"], reverse=True)[:limit]

            return results

    def get_node_by_id(self, node_id: str) -> Optional[Dict]:
        """
        根据ID获取节点详情

        参数：
            node_id: 节点ID

        返回：
            节点详情字典，包含id, name, type, properties等
        """
        with self.driver.session() as session:
            query = """
                MATCH (n {id: $node_id})
                RETURN n.id as id, n.name as name, labels(n)[0] as type, n as properties
            """
            record = session.run(query, node_id=node_id).single()

            if record:
                return {
                    "id": record["id"],
                    "name": record["name"],
                    "type": record["type"],
                    "properties": dict(record["properties"])
                }
            return None

    def get_subgraph(self, node_id: str, hops: int = 1, limit: int = 100) -> Dict:
        """
        获取节点的N跳邻居子图

        参数：
            node_id: 起始节点ID
            hops: 跳数（1或2）
            limit: 返回节点数量限制

        返回：
            子图数据，包含nodes和relationships
        """
        with self.driver.session() as session:
            query = f"""
                MATCH path = (root {{id: $node_id}})-[*1..{hops}]-(neighbor)
                RETURN path
                LIMIT {limit}
            """
            records = session.run(query, node_id=node_id)

            nodes = {}
            relationships = []

            for record in records:
                path = record["path"]

                # 提取节点
                for node in path.nodes:
                    node_id_n = node.element_id
                    if node_id_n not in nodes:
                        nodes[node_id_n] = {
                            "id": node["id"],
                            "name": node["name"],
                            "type": list(node.labels)[0],
                            "properties": dict(node)
                        }

                # 提取关系
                for rel in path.relationships:
                    relationships.append({
                        "from_id": rel.start_node["id"],
                        "to_id": rel.end_node["id"],
                        "rel_type": rel.type,
                        "properties": dict(rel) if rel.items() else {}
                    })

            return {
                "nodes": list(nodes.values()),
                "relationships": relationships
            }


# 测试用例
if __name__ == "__main__":
    import sys
    sys.path.append("d:/项目/工业智能体/knowledge_graph")
    from config import NEO4J_URI, NEO4J_USER, NEO4J_PASSWORD

    client = Neo4jClient(NEO4J_URI, NEO4J_USER, NEO4J_PASSWORD)

    try:
        # 测试搜索
        print("测试搜索功能...")
        results = client.search_nodes("8#炉", limit=5)
        print(f"搜索结果: {len(results)}个节点")
        for node in results:
            print(f"  {node['type']}: {node['name']} (分数: {node['score']})")

        # 测试获取子图
        if results:
            print("\n测试获取子图...")
            node_id = results[0]["id"]
            subgraph = client.get_subgraph(node_id, hops=1)
            print(f"节点数量: {len(subgraph['nodes'])}")
            print(f"关系数量: {len(subgraph['relationships'])}")

    finally:
        client.close()