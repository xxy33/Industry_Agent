"""
标准文件解析器
解析policy&standard/standard下的国家标准文件，提取数值限值节点

重点提取：
- GB 18485-2014《生活垃圾焚烧污染控制标准》中的排放限值
- 炉膛温度≥850℃、烟气停留时间≥2秒、炉渣热灼减率≤5%
- NOx≤300mg/m³、SO₂≤100mg/m³、颗粒物≤30mg/m³等

提取方法：
- 正则匹配含≥/≤/>/<符号的数值限值句子
- 解析Markdown表格中的限值数据
- 保存原文片段到source_text（防幻觉）

每个规则节点包含：
- rule_type: emission_limit（排放限值）/ operation_req（运行要求）
- content: 规则内容描述
- numeric_value: 数值
- numeric_op: 操作符（≥/≤/>/<）
- numeric_unit: 单位（℃/mg/m³/秒/%）
- target_device: 适用设备（基于关键词匹配）
- target_sensor: 适用传感器（基于关键词匹配）
- source_file: 标准文件路径
- source_text: 原文片段
"""

import re
from typing import List, Dict
from pathlib import Path


# 数值限值正则表达式（提取含≥/≤等符号的句子）
LIMIT_PATTERN = re.compile(
    r'[^。\n]{0,50}[≥≤><=]{1,2}\s*\d+\.?\d*\s*(?:℃|mg/m³|mg·m⁻³|秒|%|小时|ng.*?m³)[^。\n]{0,50}',
    re.DOTALL
)


def extract_limit_from_text(text: str, source_file: str) -> List[Dict]:
    """
    从文本中提取数值限值句子

    返回：
        OperationRule节点列表（rule_type="emission_limit"或"operation_req"）
    """
    matches = LIMIT_PATTERN.findall(text)

    rules = []
    for match_text in matches:
        # 提取数值、操作符、单位
        value_match = re.search(r'[≥≤><=]\s*(\d+\.?\d*)\s*(℃|mg/m³|mg·m⁻³|秒|%|ng.*?m³)', match_text)
        if not value_match:
            continue

        value = float(value_match.group(1))
        unit = value_match.group(2)

        # 提取操作符
        op_match = re.search(r'[≥≤><=]', match_text)
        op = op_match.group(0) if op_match else None

        # 推断规则类型（运行要求还是排放限值）
        if "炉膛内焚烧温度" in match_text or "烟气停留时间" in match_text or "炉渣热灼减率" in match_text:
            rule_type = "operation_req"
        else:
            rule_type = "emission_limit"

        # 推断适用设备和传感器
        target_device = infer_target_device(match_text)
        target_sensor = infer_target_sensor(match_text)

        # 生成规则名称
        rule_name = extract_rule_name(match_text)

        rule = {
            "rule_id": f"GB18485_{rule_name}_{value}{unit}",
            "rule_type": rule_type,
            "name": rule_name,
            "content": match_text.strip(),
            "numeric_value": value,
            "numeric_op": op,
            "numeric_unit": unit,
            "target_device": target_device,
            "target_sensor": target_sensor,
            "source_file": source_file,
            "source_text": match_text.strip()
        }
        rules.append(rule)

    return rules


def parse_markdown_table(table_text: str, source_file: str) -> List[Dict]:
    """
    解析Markdown表格中的限值数据

    示例表格格式：
    | 序号 | 污染物项目 | 限值 | 取值时间 |
    | 1 | 颗粒物（mg/m³） | 30 | 1 小时均值 |

    返回：
        OperationRule节点列表
    """
    # 匹配表格行
    pattern = r'\|\s*(\d+)\s*\|\s*(.+?)\s*\|\s*(\d+\.?\d*)\s*\|\s*(.+?)\s*\|'
    matches = re.findall(pattern, table_text)

    rules = []
    for seq, pollutant, limit_value, time_basis in matches:
        # 提取污染物名称和单位
        pollutant_match = re.match(r'(.+?)（(mg/m³|ng.*?m³)）', pollutant)
        if pollutant_match:
            pollutant_name = pollutant_match.group(1)
            unit = pollutant_match.group(2)
        else:
            pollutant_name = pollutant
            unit = "mg/m³"  # 默认单位

        value = float(limit_value)

        # 推断操作符（排放限值通常是≤）
        op = "≤"

        # 推断适用设备
        target_device = infer_target_device_from_pollutant(pollutant_name)

        # 推断适用传感器
        target_sensor = infer_sensor_from_pollutant(pollutant_name)

        rule = {
            "rule_id": f"GB18485_{pollutant_name}_{time_basis}_{value}",
            "rule_type": "emission_limit",
            "name": f"{pollutant_name}排放限值（{time_basis}）",
            "content": f"{pollutant_name}排放限值{op}{value}{unit}（{time_basis}）",
            "numeric_value": value,
            "numeric_op": op,
            "numeric_unit": unit,
            "target_device": target_device,
            "target_sensor": target_sensor,
            "source_file": source_file,
            "source_text": f"| {seq} | {pollutant} | {limit_value} | {time_basis} |"
        }
        rules.append(rule)

    return rules


def extract_rule_name(match_text: str) -> str:
    """
    从原文片段中提取规则名称
    """
    if "炉膛内焚烧温度" in match_text:
        return "炉膛温度限值"
    if "烟气停留时间" in match_text:
        return "烟气停留时间限值"
    if "炉渣热灼减率" in match_text:
        return "炉渣热灼减率限值"
    if "颗粒物" in match_text:
        return "颗粒物排放限值"
    if "氮氧化物" in match_text or "NOx" in match_text:
        return "NOx排放限值"
    if "二氧化硫" in match_text or "SO2" in match_text or "SO₂" in match_text:
        return "SO2排放限值"
    if "氯化氢" in match_text or "HCl" in match_text:
        return "HCl排放限值"
    return "排放限值"


def infer_target_device(match_text: str) -> str:
    """
    推断适用设备
    """
    if "炉膛" in match_text:
        return "8#炉炉膛"
    if "烟囱" in match_text or "排放烟气" in match_text:
        return "8#炉烟囱"
    if "颗粒物" in match_text or "NOx" in match_text or "SO2" in match_text:
        return "8#炉烟囱"  # 污染物排放口
    return "8#炉"  # 默认


def infer_target_sensor(match_text: str) -> str:
    """
    推断适用传感器
    """
    if "温度" in match_text and "炉膛" in match_text:
        return "8#炉炉膛上部温度"
    if "颗粒物" in match_text:
        return "颗粒物浓度传感器"  # 注：CSV中无此列，二期考虑
    if "NOx" in match_text or "氮氧化物" in match_text:
        return "8#炉烟囱出口烟气NOx折算值"
    if "SO2" in match_text or "二氧化硫" in match_text or "SO₂" in match_text:
        return "8#炉烟囱出口烟气SO2折算值"
    return None  # 未匹配到传感器


def infer_target_device_from_pollutant(pollutant_name: str) -> str:
    """
    从污染物名称推断适用设备
    """
    return "8#炉烟囱"  # 所有污染物排放口


def infer_sensor_from_pollutant(pollutant_name: str) -> str:
    """
    从污染物名称推断适用传感器
    """
    if "颗粒物" in pollutant_name:
        return None  # CSV中无颗粒物传感器
    if "氮氧化物" in pollutant_name or "NOx" in pollutant_name:
        return "8#炉烟囱出口烟气NOx折算值"
    if "二氧化硫" in pollutant_name or "SO2" in pollutant_name:
        return "8#炉烟囱出口烟气SO2折算值"
    if "氯化氢" in pollutant_name or "HCl" in pollutant_name:
        return None  # CSV中无HCl传感器
    return None


def parse_standard_file(standard_path: str) -> List[Dict]:
    """
    解析单个标准文件，提取所有限值规则

    返回：
        OperationRule节点列表
    """
    print(f"解析标准文件: {standard_path}")

    with open(standard_path, "r", encoding="utf-8") as f:
        content = f.read()

    # 提取文本中的限值句子
    text_rules = extract_limit_from_text(content, standard_path)

    # 提取Markdown表格中的限值（表4）
    # 匹配：表 4 生活垃圾焚烧炉排放烟气中污染物限值
    table_match = re.search(
        r'表 4 生活垃圾焚烧炉排放烟气中污染物限值.*?\n\n(.*?)\n\n',
        content,
        re.DOTALL
    )
    table_rules = []
    if table_match:
        table_text = table_match.group(1)
        table_rules = parse_markdown_table(table_text, standard_path)

    all_rules = text_rules + table_rules

    print(f"  提取文本限值: {len(text_rules)}条")
    print(f"  提取表格限值: {len(table_rules)}条")
    print(f"  总计: {len(all_rules)}条规则")

    return all_rules


def parse_all_standards(standard_dir: str, limit_files: List[str] = None) -> List[Dict]:
    """
    解析所有标准文件（或指定的关键文件）

    参数：
        standard_dir: 标准目录路径
        limit_files: 限制解析指定文件（原型阶段只解析GB18485）

    返回：
        所有标准的规则节点列表
    """
    if limit_files:
        # 只解析指定的关键文件
        standard_files = [Path(standard_dir) / fname for fname in limit_files]
    else:
        # 解析所有标准文件
        standard_files = Path(standard_dir).glob("*.md")

    all_rules = []
    for standard_path in standard_files:
        if standard_path.exists():
            rules = parse_standard_file(str(standard_path))
            all_rules.extend(rules)

    print(f"\n总计提取标准规则: {len(all_rules)}条")
    return all_rules


# 测试用例
if __name__ == "__main__":
    # 原型阶段只解析GB18485-2014
    standard_file = "d:/项目/工业智能体/policy&standard/standard/GB 18485-2014  生活垃圾焚烧污染控制标准.md"
    rules = parse_standard_file(standard_file)

    print("\n示例规则（前10条）：")
    for rule in rules[:10]:
        print(f"  [{rule['rule_type']}] {rule['name']}")
        print(f"    限值: {rule['numeric_op']} {rule['numeric_value']} {rule['numeric_unit']}")
        print(f"    适用设备: {rule['target_device']}")
        if rule['target_sensor']:
            print(f"    适用传感器: {rule['target_sensor']}")
        print(f"    原文: {rule['source_text'][:80]}...")