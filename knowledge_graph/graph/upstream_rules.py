"""
硬编码上下游拓扑关系（防幻觉核心）
所有设备拓扑关系基于流程图和工艺文档，不从文本提取

工艺流程拓扑：
1. 物料流（垃圾）：推料器→干燥炉排→燃烧炉排→燃尽炉排
2. 烟气流：炉膛→省煤器→反应塔→SCR反应器→烟囱
3. 风流：一次风母管→炉排各段，二次风母管→炉膛，烟气再循环→炉膛
4. 脱硝剂流：SNCR→炉膛，SCR氨水→SCR反应器
5. 脱酸剂流：SDA石灰浆→反应塔
"""

from typing import List, Dict

# 物料流拓扑（垃圾焚烧过程）
MATERIAL_FLOW = [
    ("8#炉推料器", "干燥炉排"),      # 垃圾从推料器进入干燥段
    ("干燥炉排", "燃烧炉排"),        # 干燥后进入燃烧段
    ("燃烧炉排", "燃尽炉排"),        # 燃烧后进入燃尽段
    ("燃尽炉排", "排渣口")           # 燃尽后排出灰渣（二期考虑）
]

# 烟气流拓扑（烟气净化过程）
FLUE_GAS_FLOW = [
    ("8#炉炉膛", "8#炉省煤器"),      # 炉膛高温烟气进入省煤器换热
    ("8#炉省煤器", "8#炉锅炉"),      # 经过锅炉换热（二期考虑）
    ("8#炉锅炉", "8#炉反应塔"),      # 进入反应塔脱酸
    ("8#炉反应塔", "SCR反应器"),     # 进入SCR脱硝
    ("SCR反应器", "8#炉烟囱")        # 净化后从烟囱排放
]

# 风流拓扑（配风系统）
AIR_FLOW = [
    # 一次风至炉排各段
    ("8#炉一次风母管", "一次风段1"),  # 至干燥段前部
    ("8#炉一次风母管", "一次风段2"),  # 至干燥段后部
    ("8#炉一次风母管", "一次风段3"),  # 至燃烧段前部
    ("8#炉一次风母管", "一次风段4"),  # 至燃烧段中部
    ("8#炉一次风母管", "一次风段5"),  # 至燃烧段后部
    ("8#炉一次风母管", "一次风段6"),  # 至燃尽段

    # 二次风至炉膛
    ("8#炉二次风母管", "8#炉炉膛"),  # 二次风进入炉膛上部助燃

    # 烟气再循环至炉膛
    ("8#炉烟气再循环", "8#炉炉膛"),  # 再循环烟气回到炉膛调温

    # 一次风段至炉排
    ("一次风段1", "干燥炉排"),
    ("一次风段2", "干燥炉排"),
    ("一次风段3", "燃烧炉排"),
    ("一次风段4", "燃烧炉排"),
    ("一次风段5", "燃烧炉排"),
    ("一次风段6", "燃尽炉排")
]

# 脱硝剂流拓扑
DENOX_FLOW = [
    ("8#炉SNCR", "8#炉炉膛"),        # SNCR在炉膛内喷氨脱硝
    ("SCR氨水管路", "SCR反应器")     # SCR氨水进入SCR反应器催化脱硝
]

# 脱酸剂流拓扑
DEACID_FLOW = [
    ("8#炉SDA", "8#炉反应塔")        # SDA石灰浆进入反应塔脱酸
]

# 冷却水/蒸汽流拓扑（二期考虑）
COOLING_FLOW = [
    ("8#炉SDA冷却水管路", "8#炉反应塔"),  # SDA冷却水降低反应塔温度
    ("8#炉锅炉", "汽轮机")               # 蒸汽驱动汽轮机发电（二期）
]


def generate_upstream_relations() -> List[Dict]:
    """
    生成所有UPSTREAM_OF关系

    返回：
        关系列表，每个关系包含：
        {
            "from_id": str (上游设备),
            "to_id": str (下游设备),
            "rel_type": "UPSTREAM_OF",
            "flow_type": str (物料流/烟气流/风流等)
        }
    """
    relations = []

    # 物料流
    for from_dev, to_dev in MATERIAL_FLOW:
        relations.append({
            "from_id": from_dev,
            "to_id": to_dev,
            "rel_type": "UPSTREAM_OF",
            "flow_type": "物料流"
        })

    # 烟气流
    for from_dev, to_dev in FLUE_GAS_FLOW:
        relations.append({
            "from_id": from_dev,
            "to_id": to_dev,
            "rel_type": "UPSTREAM_OF",
            "flow_type": "烟气流"
        })

    # 风流
    for from_dev, to_dev in AIR_FLOW:
        relations.append({
            "from_id": from_dev,
            "to_id": to_dev,
            "rel_type": "UPSTREAM_OF",
            "flow_type": "风流"
        })

    # 脱硝剂流
    for from_dev, to_dev in DENOX_FLOW:
        relations.append({
            "from_id": from_dev,
            "to_id": to_dev,
            "rel_type": "UPSTREAM_OF",
            "flow_type": "脱硝剂流"
        })

    # 脱酸剂流
    for from_dev, to_dev in DEACID_FLOW:
        relations.append({
            "from_id": from_dev,
            "to_id": to_dev,
            "rel_type": "UPSTREAM_OF",
            "flow_type": "脱酸剂流"
        })

    print(f"生成UPSTREAM_OF关系: {len(relations)}条")
    print(f"  物料流: {len(MATERIAL_FLOW)}条")
    print(f"  烟气流: {len(FLUE_GAS_FLOW)}条")
    print(f"  风流: {len(AIR_FLOW)}条")
    print(f"  脱硝剂流: {len(DENOX_FLOW)}条")
    print(f"  脱酸剂流: {len(DEACID_FLOW)}条")

    return relations


def get_all_topology_devices() -> List[str]:
    """
    获取拓扑关系中涉及的所有设备名称（用于检查设备词典完整性）

    返回：
        设备名称列表（去重）
    """
    all_devices = set()

    for flow_list in [MATERIAL_FLOW, FLUE_GAS_FLOW, AIR_FLOW, DENOX_FLOW, DEACID_FLOW]:
        for from_dev, to_dev in flow_list:
            all_devices.add(from_dev)
            all_devices.add(to_dev)

    return sorted(list(all_devices))


# 测试用例
if __name__ == "__main__":
    relations = generate_upstream_relations()

    print("\n示例关系（前10条）：")
    for rel in relations[:10]:
        print(f"  {rel['from_id']} → {rel['to_id']} ({rel['flow_type']})")

    print("\n所有涉及的设备：")
    all_devices = get_all_topology_devices()
    for device in all_devices:
        print(f"  {device}")