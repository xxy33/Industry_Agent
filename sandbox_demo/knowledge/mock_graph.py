"""知识图谱接口 — 对接 Neo4j 图谱（任务一），硬编码数据作为 fallback"""

from neo4j import GraphDatabase
from sandbox_demo.config import NEO4J_URI, NEO4J_USER, NEO4J_PASSWORD

# ============================================================
# Neo4j Client (lightweight, reuses task-1's schema)
# ============================================================

_driver = None


def _get_driver():
    global _driver
    if _driver is None:
        try:
            _driver = GraphDatabase.driver(NEO4J_URI, auth=(NEO4J_USER, NEO4J_PASSWORD))
            _driver.verify_connectivity()
        except Exception as e:
            print(f"[知识图谱] Neo4j 连接失败: {e}，将使用本地 fallback 数据")
            _driver = None
    return _driver


def _neo4j_available() -> bool:
    return _get_driver() is not None


def get_neo4j_status() -> dict:
    """返回 Neo4j 连接状态，供界面展示"""
    driver = _get_driver()
    if driver is None:
        return {"connected": False, "node_count": 0, "uri": NEO4J_URI}
    try:
        with driver.session() as session:
            result = session.run("MATCH (n) RETURN count(n) AS cnt").single()
            count = result["cnt"] if result else 0
        return {"connected": True, "node_count": count, "uri": NEO4J_URI}
    except Exception:
        return {"connected": False, "node_count": 0, "uri": NEO4J_URI}


def _short_source(path: str) -> str:
    """截取 source_file 路径为短文件名"""
    if not path:
        return ""
    import os
    name = os.path.basename(path)
    # If from control_strategies, keep directory prefix
    if "control_strategies" in path:
        return f"control_strategies/{name}"
    if "standard" in path:
        return name
    if "policy" in path:
        return name
    return name


def _escape_lucene(query: str) -> str:
    """转义 Lucene 特殊字符，防止全文搜索语法错误"""
    special_chars = r'+-&|!(){}[]^"~*?:\/'
    escaped = []
    for ch in query:
        if ch in special_chars:
            escaped.append(f"\\{ch}")
        else:
            escaped.append(ch)
    return "".join(escaped)


# ============================================================
# 核心查询函数
# ============================================================

def query_equipment(name: str) -> dict:
    """查询设备信息及其上下游关系、传感器"""
    driver = _get_driver()
    if driver is None:
        return _fallback_query_equipment(name)

    with driver.session() as session:
        # 全文搜索设备
        records = session.run(
            "CALL db.index.fulltext.queryNodes('device_name_ft', $kw) "
            "YIELD node, score "
            "RETURN node.id AS id, node.name AS name, node.device_type AS device_type, "
            "       node.source_file AS source_file, score "
            "LIMIT 1",
            kw=_escape_lucene(name),
        ).data()

        if not records:
            return {"error": f"未找到设备: {name}"}

        device = records[0]
        device_id = device["id"]

        # 查上游
        upstream = session.run(
            "MATCH (up)-[:UPSTREAM_OF]->(d {id: $did}) RETURN up.name AS name",
            did=device_id,
        ).data()

        # 查下游
        downstream = session.run(
            "MATCH (d {id: $did})-[:UPSTREAM_OF]->(down) RETURN down.name AS name",
            did=device_id,
        ).data()

        # 查传感器
        sensors = session.run(
            "MATCH (d {id: $did})-[:HAS_SENSOR]->(s) RETURN s.name AS name, s.unit AS unit",
            did=device_id,
        ).data()

        return {
            "name": device["name"],
            "type": "物理设备",
            "device_type": device.get("device_type", ""),
            "upstream": [r["name"] for r in upstream] or ["无"],
            "downstream": [r["name"] for r in downstream] or ["无"],
            "parameters": [r["name"] for r in sensors],
            "source_file": device.get("source_file", ""),
        }


def query_rules(condition: str) -> list:
    """根据条件描述查询适用的操作法则"""
    driver = _get_driver()
    if driver is None:
        return _fallback_query_rules(condition)

    keywords = condition.replace("，", " ").replace(",", " ").split()
    all_rules = []
    seen_ids = set()

    with driver.session() as session:
        for kw in keywords:
            if not kw.strip():
                continue
            records = session.run(
                "CALL db.index.fulltext.queryNodes('rule_content_ft', $kw) "
                "YIELD node, score "
                "RETURN node.id AS id, node.name AS name, node.rule_type AS rule_type, "
                "       node.content AS content, node.source_file AS source_file, "
                "       node.source_text AS source_text, score "
                "ORDER BY score DESC LIMIT 5",
                kw=_escape_lucene(kw),
            ).data()

            for r in records:
                if r["id"] not in seen_ids:
                    seen_ids.add(r["id"])
                    all_rules.append({
                        "id": r["id"],
                        "name": r["name"],
                        "rule_type": r.get("rule_type", ""),
                        "content": r.get("content", ""),
                        "source_file": r.get("source_file", ""),
                        "source_text": r.get("source_text", ""),
                    })

    return all_rules[:10] if all_rules else _fallback_query_rules(condition)


def get_equipment_context(trigger_description: str) -> str:
    """根据触发描述生成设备关联上下文（供Agent使用）"""
    context_parts = []

    # 关键词 → 设备名映射
    keyword_equipment_map = {
        "炉温": ["8#炉炉膛", "燃烧炉排", "8#炉一次风母管"],
        "料层": ["干燥炉排", "燃烧炉排", "燃尽炉排", "8#炉推料器"],
        "氧量": ["8#炉一次风母管", "8#炉二次风母管", "8#炉省煤器"],
        "蒸汽": ["8#炉锅炉"],
        "SO2": ["8#炉反应塔", "8#炉SDA"],
        "NOx": ["8#炉SNCR", "SCR反应器"],
        "风量": ["8#炉一次风母管", "8#炉二次风母管", "8#炉烟气再循环"],
        "推料": ["8#炉推料器"],
        "堆积": ["干燥炉排", "燃烧炉排", "燃尽炉排", "8#炉推料器"],
        "排放": ["8#炉烟囱", "8#炉反应塔", "SCR反应器"],
    }

    # 收集相关设备
    related_equipment = set()
    for keyword, equipments in keyword_equipment_map.items():
        if keyword in trigger_description:
            related_equipment.update(equipments)

    if not related_equipment:
        related_equipment = {"8#炉炉膛", "8#炉一次风母管", "8#炉锅炉"}

    # 查询每个设备
    for eq_name in related_equipment:
        info = query_equipment(eq_name)
        if "error" not in info:
            params_str = ", ".join(info.get("parameters", [])) or "无"
            context_parts.append(
                f"**{info['name']}** ({info.get('device_type', '物理设备')})\n"
                f"  - 传感器: {params_str}\n"
                f"  - 上游: {', '.join(info.get('upstream', ['无']))}\n"
                f"  - 下游: {', '.join(info.get('downstream', ['无']))}"
            )

    # 查询相关操作法则
    rules = query_rules(trigger_description)
    if rules:
        context_parts.append("\n**适用操作法则（来自知识图谱）:**")
        for r in rules:
            source = _short_source(r.get("source_file", ""))
            source_label = f" (来源: {source})" if source else ""
            content = r.get("content") or r.get("source_text") or r.get("name", "")
            # Truncate very long content
            if len(content) > 200:
                content = content[:200] + "..."
            context_parts.append(f"- **{r['name']}**: {content}{source_label}")

    return "\n".join(context_parts)


# ============================================================
# Fallback: 硬编码数据（Neo4j 不可用时使用）
# ============================================================

_FALLBACK_EQUIPMENT = {
    "垃圾料斗": {"type": "物理设备", "downstream": ["推料器"], "parameters": ["料位"], "upstream": ["无"]},
    "推料器": {"type": "物理设备", "upstream": ["垃圾料斗"], "downstream": ["干燥炉排"], "parameters": ["推料器行程", "推料器速度"]},
    "干燥炉排": {"type": "物理设备", "upstream": ["推料器"], "downstream": ["燃烧炉排"], "parameters": ["干燥炉排行程", "炉排上部垃圾料层厚度"]},
    "燃烧炉排": {"type": "物理设备", "upstream": ["干燥炉排"], "downstream": ["燃尽炉排"], "parameters": ["燃烧炉排行程", "炉排中间垃圾料层厚度", "燃烧炉排上部烟温"]},
    "燃尽炉排": {"type": "物理设备", "upstream": ["燃烧炉排"], "downstream": ["排渣口"], "parameters": ["燃尽炉排行程", "炉排下部垃圾料层厚度", "燃尽炉排上部烟温"]},
    "一次风系统": {"type": "物理设备", "downstream": ["干燥炉排", "燃烧炉排", "燃尽炉排"], "parameters": ["一次风母管流量", "一次风段1-6占比"], "upstream": ["无"]},
    "二次风/再循环风": {"type": "物理设备", "downstream": ["燃烧炉排上部空间"], "parameters": ["二次风母管流量", "烟气再循环流量"], "upstream": ["无"]},
    "余热锅炉": {"type": "物理设备", "upstream": ["燃烧炉排"], "downstream": ["省煤器", "脱硝单元"], "parameters": ["出口蒸汽流量", "炉膛上部温度"]},
    "SDA反应塔": {"type": "物理设备", "upstream": ["脱硝单元"], "downstream": ["烟囱"], "parameters": ["石灰浆流量", "冷却水流量", "SO2折算值"]},
}

_FALLBACK_RULES = [
    {"id": "R001", "name": "炉膛温度红线", "content": "炉膛温度 < 850°C → 必须立即提升炉温", "source_file": "GB 18485-2014"},
    {"id": "R002", "name": "SO2排放限值", "content": "烟囱SO2 > 80 mg/m³ → 增加SDA石灰浆", "source_file": "GB 18485-2014"},
    {"id": "R003", "name": "NOx排放限值", "content": "烟囱NOx > 250 mg/m³ → 增加SNCR/SCR氨水", "source_file": "GB 18485-2014"},
    {"id": "R004", "name": "料层堆积处置", "content": "料层厚度 > 260mm → 减料+加速炉排+保持一次风量", "source_file": "运行经验"},
    {"id": "R005", "name": "风大火虚处置", "content": "一次风量>120k且氧量>6%且炉温偏低 → 调炉排和减料", "source_file": "运行经验"},
    {"id": "R006", "name": "蒸汽产出偏低", "content": "蒸汽流量<70t/h → 排查料层/进料/风量原因", "source_file": "运行经验"},
]


def _fallback_query_equipment(name: str) -> dict:
    for key, info in _FALLBACK_EQUIPMENT.items():
        if name in key or key in name:
            return {"name": key, **info}
    return {"error": f"未找到设备: {name}"}


def _fallback_query_rules(condition: str) -> list:
    matched = []
    keywords = condition.replace("，", " ").replace(",", " ").split()
    for rule in _FALLBACK_RULES:
        rule_text = f"{rule['name']} {rule['content']}"
        if any(kw in rule_text for kw in keywords):
            matched.append(rule)
    return matched if matched else _FALLBACK_RULES
