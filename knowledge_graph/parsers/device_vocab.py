"""
静态设备词典（防幻觉核心）
手工编写，覆盖CSV全部46列中出现的所有设备
用于CSV列名解析时的最长前缀匹配

设备分类：
1. 炉本体系统：炉膛、推料器、炉排（干燥/燃烧/燃尽）
2. 风系统：一次风母管、二次风母管、一次风段1~6、烟气再循环
3. 传热系统：省煤器、锅炉
4. 烟气处理系统：反应塔、SNCR、SCR、SDA、烟囱
"""

# 设备词典：设备名称 → 设备信息
# 格式：{设备名: {"device_type": 设备类型, "aliases": [别名列表]}}
DEVICE_VOCAB = {
    # 炉本体系统
    "8#炉炉膛": {
        "device_type": "炉本体",
        "aliases": ["炉膛"]
    },
    "8#炉推料器": {
        "device_type": "炉本体",
        "aliases": ["推料器"]
    },
    "8#炉炉排": {
        "device_type": "炉本体",
        "aliases": ["炉排"]
    },
    "干燥炉排": {
        "device_type": "炉本体",
        "aliases": ["干燥段炉排"]
    },
    "燃烧炉排": {
        "device_type": "炉本体",
        "aliases": ["燃烧段炉排", "8#炉燃烧炉排"]
    },
    "燃尽炉排": {
        "device_type": "炉本体",
        "aliases": ["燃烬炉排", "燃尽段炉排", "8#炉燃烬炉排"]
    },

    # 风系统
    "8#炉一次风母管": {
        "device_type": "风系统",
        "aliases": ["一次风母管"]
    },
    "8#炉二次风母管": {
        "device_type": "风系统",
        "aliases": ["二次风母管"]
    },
    "一次风段1": {
        "device_type": "风系统",
        "aliases": ["一次风至第一段炉排"]
    },
    "一次风段2": {
        "device_type": "风系统",
        "aliases": ["一次风至第二段炉排"]
    },
    "一次风段3": {
        "device_type": "风系统",
        "aliases": ["一次风至第三段炉排"]
    },
    "一次风段4": {
        "device_type": "风系统",
        "aliases": ["一次风至第四段炉排"]
    },
    "一次风段5": {
        "device_type": "风系统",
        "aliases": ["一次风至第五段炉排"]
    },
    "一次风段6": {
        "device_type": "风系统",
        "aliases": ["一次风至第六段炉排"]
    },
    "8#炉烟气再循环": {
        "device_type": "风系统",
        "aliases": ["烟气再循环"]
    },

    # 传热系统
    "8#炉省煤器": {
        "device_type": "传热系统",
        "aliases": ["省煤器"]
    },
    "8#炉锅炉": {
        "device_type": "传热系统",
        "aliases": ["锅炉", "余热锅炉"]
    },

    # 烟气处理系统
    "8#炉反应塔": {
        "device_type": "烟气处理",
        "aliases": ["反应塔", "SDA反应塔"]
    },
    "8#炉SNCR": {
        "device_type": "烟气处理",
        "aliases": ["SNCR", "选择性非催化还原"]
    },
    "SCR反应器": {
        "device_type": "烟气处理",
        "aliases": ["SCR", "选择性催化还原"]
    },
    "8#炉SDA": {
        "device_type": "烟气处理",
        "aliases": ["SDA", "半干法脱酸"]
    },
    "8#炉烟囱": {
        "device_type": "排放口",
        "aliases": ["烟囱", "排放口"]
    }
}

# 设备ID生成规则：标准化设备名作为ID
def normalize_device_name(raw_name: str) -> str:
    """
    将原始设备名标准化为统一ID
    例如："8#炉炉膛" → "8#炉炉膛"
          "燃烧炉排" → "干燥炉排"
    """
    # 直接匹配词典
    for canonical_name, info in DEVICE_VOCAB.items():
        if raw_name == canonical_name or raw_name in info.get("aliases", []):
            return canonical_name

    # 未找到匹配，返回原名（异常情况）
    return raw_name

def get_device_type(device_name: str) -> str:
    """
    获取设备类型
    返回：炉本体 / 风系统 / 传热系统 / 烟气处理 / 排放口
    """
    canonical_name = normalize_device_name(device_name)
    if canonical_name in DEVICE_VOCAB:
        return DEVICE_VOCAB[canonical_name]["device_type"]
    return "未知类型"

# 测试用例
if __name__ == "__main__":
    test_cases = [
        "8#炉炉膛",
        "燃烧炉排",
        "燃烬炉排",  # 注意这个别名
        "一次风至第一段炉排",
        "SCR反应器"
    ]

    for test in test_cases:
        canonical = normalize_device_name(test)
        device_type = get_device_type(test)
        print(f"{test} → 标准名: {canonical}, 类型: {device_type}")