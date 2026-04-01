"""
政策文件解析器
解析policy&standard/policy下的政策文件，提取违规判定规则

重点提取：
- 《生活垃圾焚烧发电厂自动监测数据应用管理规定》中的违规判定条件
- 超标处罚规则
- 累计违规判定（如"5分钟均值低于850℃单日累计超过5次"）

提取方法：
- 搜索含"处罚"/"超标"/"违规"/"累计"关键词的段落
- 正则提取数值限值和判定条件
- 保存原文片段到source_text（防幻觉）

每个规则节点包含：
- rule_type: violation_criterion（违规判定）
- content: 违规判定条件描述
- numeric_value: 数值（如有）
- numeric_op: 操作符（如"累计超过"/"低于"）
- numeric_unit: 单位（次/小时等）
- target_device: 适用设备（基于关键词匹配）
- source_file: 政策文件路径
- source_text: 原文片段
"""

import re
from typing import List, Dict
from pathlib import Path


# 违规关键词
VIOLATION_KEYWORDS = ["处罚", "超标", "违规", "累计", "低于", "高于", "超过", "不符合"]

# 数值+时间组合模式（如"5分钟均值"、"1小时均值"、"单日累计超过5次"）
TIME_VALUE_PATTERN = re.compile(
    r'(\d+)(分钟|小时|日|天).{0,10}(均值|累计|超过|低于).{0,10}(\d+)',
    re.DOTALL
)


def extract_violation_rules(text: str, source_file: str) -> List[Dict]:
    """
    从文本中提取违规判定规则

    返回：
        OperationRule节点列表（rule_type="violation_criterion"）
    """
    # 按段落分割
    paragraphs = text.split('\n\n')

    rules = []
    for para in paragraphs:
        # 检查是否包含违规关键词
        if not any(kw in para for kw in VIOLATION_KEYWORDS):
            continue

        # 提取数值判定条件
        matches = TIME_VALUE_PATTERN.findall(para)

        for match in matches:
            time_value, time_unit, condition, threshold = match

            # 构建规则内容
            rule_name = extract_rule_name_from_paragraph(para)

            # 推断适用设备
            target_device = infer_target_device_from_paragraph(para)

            # 生成规则ID
            rule_id = f"policy_{rule_name}_{time_value}{time_unit}_{threshold}"

            rule = {
                "rule_id": rule_id,
                "rule_type": "violation_criterion",
                "name": rule_name,
                "content": para.strip(),
                "numeric_value": int(threshold),
                "numeric_op": condition,  # "累计超过"/"低于"等
                "numeric_unit": f"{time_value}{time_unit}",
                "target_device": target_device,
                "source_file": source_file,
                "source_text": para.strip()
            }
            rules.append(rule)

        # 如果没有匹配到数值条件，但包含违规关键词，也保存为规则
        if not matches and any(kw in para for kw in ["处罚", "超标", "违规"]):
            rule_name = extract_rule_name_from_paragraph(para)
            target_device = infer_target_device_from_paragraph(para)

            rule = {
                "rule_id": f"policy_{rule_name}_general",
                "rule_type": "violation_criterion",
                "name": rule_name,
                "content": para.strip(),
                "numeric_value": None,
                "numeric_op": None,
                "numeric_unit": None,
                "target_device": target_device,
                "source_file": source_file,
                "source_text": para.strip()
            }
            rules.append(rule)

    return rules


def extract_rule_name_from_paragraph(para: str) -> str:
    """
    从段落中提取规则名称
    """
    if "炉膛内焚烧温度" in para or "850" in para:
        return "炉膛温度违规判定"
    if "氮氧化物" in para or "NOx" in para:
        return "NOx超标判定"
    if "二氧化硫" in para or "SO2" in para or "SO₂" in para:
        return "SO2超标判定"
    if "颗粒物" in para:
        return "颗粒物超标判定"
    if "一氧化碳" in para or "CO" in para:
        return "CO超标判定"
    if "自动监测数据" in para:
        return "自动监测数据违规判定"
    return "违规判定"


def infer_target_device_from_paragraph(para: str) -> str:
    """
    从段落推断适用设备
    """
    if "炉膛" in para:
        return "8#炉炉膛"
    if "烟囱" in para or "排放" in para:
        return "8#炉烟囱"
    if "焚烧炉" in para:
        return "8#炉炉膛"
    return "8#炉"  # 默认


def parse_policy_file(policy_path: str) -> List[Dict]:
    """
    解析单个政策文件，提取违规判定规则

    返回：
        OperationRule节点列表
    """
    print(f"解析政策文件: {policy_path}")

    with open(policy_path, "r", encoding="utf-8") as f:
        content = f.read()

    rules = extract_violation_rules(content, policy_path)

    print(f"  提取违规判定规则: {len(rules)}条")

    return rules


def parse_all_policies(policy_dir: str, key_files: List[str] = None) -> List[Dict]:
    """
    解析所有政策文件（或指定的关键文件）

    参数：
        policy_dir: 政策目录路径
        key_files: 关键政策文件列表（原型阶段优先解析）

    返回：
        所有政策的规则节点列表
    """
    if key_files:
        # 只解析指定的关键文件
        policy_files = []
        for fname in key_files:
            # 搜索匹配的文件（处理可能的文件名匹配）
            matches = list(Path(policy_dir).glob(f"*{fname}*"))
            if matches:
                policy_files.extend(matches)
    else:
        # 解析所有政策文件
        policy_files = Path(policy_dir).glob("*.md")

    all_rules = []
    for policy_path in policy_files:
        if policy_path.exists():
            rules = parse_policy_file(str(policy_path))
            all_rules.extend(rules)

    print(f"\n总计提取政策规则: {len(all_rules)}条")
    return all_rules


# 测试用例
if __name__ == "__main__":
    # 原型阶段重点解析自动监测数据应用管理规定
    policy_file = "d:/项目/工业智能体/policy&standard/policy/生活垃圾焚烧发电厂自动监测数据应用管理规定.md"
    rules = parse_policy_file(policy_file)

    print("\n示例规则（前5条）：")
    for rule in rules[:5]:
        print(f"  [{rule['rule_type']}] {rule['name']}")
        print(f"    内容: {rule['content'][:100]}...")
        if rule['numeric_value']:
            print(f"    数值: {rule['numeric_op']} {rule['numeric_value']} ({rule['numeric_unit']})")
        print(f"    适用设备: {rule['target_device']}")
        print(f"    原文: {rule['source_text'][:80]}...")