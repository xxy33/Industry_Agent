"""
Markdown报告解析器
解析control_strategies下的AI诊断报告，提取操作规则节点

提取三类规则：
1. adjustment_action（操作调整记录）：从"操作变量执行记录"段提取HH:MM调增/减动作
2. diagnosis_label（工况标签）：从§4.2提取结构化标签
3. strategy（最优策略）：从§5提取策略表格

每个规则节点包含：
- rule_type: 调整记录/工况标签/策略
- content: 规则内容
- numeric_value: 数值（如有）
- numeric_op: 操作符（增/减）
- numeric_unit: 单位
- source_file: 报告文件名
- source_text: 原文片段
"""

import re
from typing import List, Dict
from pathlib import Path


def extract_adjustment_actions(report_path: str) -> List[Dict]:
    """
    提取操作变量执行记录段中的调整动作

    格式示例：
    [8#炉一次风母管流量] | ... 动作: 10:36调增6240.36

    返回：
        OperationRule节点列表（rule_type="adjustment_action"）
    """
    with open(report_path, "r", encoding="utf-8") as f:
        content = f.read()

    # 提取"操作变量执行记录"段（从分隔线开始到下一个分隔线）
    match = re.search(r"============================== 操作变量执行记录 ==============================(.*?)==============================", content, re.DOTALL)
    if not match:
        return []

    section_text = match.group(1)

    # 匹配：[变量名] | ... 动作: HH:MM调增/减N.N
    pattern = r'\[(.+?)\]\s*\|\s*.+?\|\s*.+?\|\s*.+?\|\s*动作:\s*(.+)'
    matches = re.findall(pattern, section_text)

    rules = []
    for var_name, action_text in matches:
        # 提取具体动作：HH:MM调增/减N.N
        action_details = re.findall(r'(\d{2}:\d{2})调(增|减)([\d.]+)', action_text)

        for time, op, value in action_details:
            # 推断单位（从变量名）
            unit = infer_unit_from_var_name(var_name)

            rule = {
                "rule_id": f"{Path(report_path).stem}_{var_name}_{time}",
                "rule_type": "adjustment_action",
                "name": f"{var_name}调整",
                "content": f"{time}对{var_name}调{op}{value}{unit}",
                "numeric_value": float(value),
                "numeric_op": op,
                "numeric_unit": unit,
                "target_device": extract_device_from_var_name(var_name),
                "source_file": report_path,
                "source_text": f"[{var_name}] ... 动作: {time}调{op}{value}"
            }
            rules.append(rule)

    return rules


def extract_diagnosis_labels(report_path: str) -> List[Dict]:
    """
    提取§4.2核心工况结构化标签

    格式示例：
    **燃料特性**: 高密度/热值低

    返回：
        OperationRule节点列表（rule_type="diagnosis_label"）
    """
    with open(report_path, "r", encoding="utf-8") as f:
        content = f.read()

    # 提取§4.2段
    match = re.search(r"### 4\.2 核心工况结构化标签(.*?)## 5\. 未来20分钟最佳的调节策略", content, re.DOTALL)
    if not match:
        return []

    section_text = match.group(1)

    # 匹配：**标签名**: 标签值
    pattern = r'\*\*(.+?)\*\*:\s*(.+)'
    matches = re.findall(pattern, section_text)

    rules = []
    for label_name, label_value in matches:
        rule = {
            "rule_id": f"{Path(report_path).stem}_label_{label_name}",
            "rule_type": "diagnosis_label",
            "name": label_name,
            "content": label_value,
            "numeric_value": None,
            "numeric_op": None,
            "numeric_unit": None,
            "target_device": "8#炉",  # 工况标签适用于整体炉
            "source_file": report_path,
            "source_text": f"**{label_name}**: {label_value}"
        }
        rules.append(rule)

    return rules


def extract_strategy_table(report_path: str) -> List[Dict]:
    """
    提取§5最优调节策略表格

    格式示例（Markdown表格）：
    | 调控维度 | 优化方向 | 最佳幅度范围 | 策略逻辑 |

    返回：
        OperationRule节点列表（rule_type="strategy"）
    """
    with open(report_path, "r", encoding="utf-8") as f:
        content = f.read()

    # 提取§5段
    match = re.search(r"## 5\. 未来20分钟最佳的调节策略(.*?)$", content, re.DOTALL)
    if not match:
        return []

    section_text = match.group(1)

    # 匹配Markdown表格行（跳过表头）
    pattern = r'\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|'
    matches = re.findall(pattern, section_text)

    rules = []
    for i, (dim, direction, magnitude, logic) in enumerate(matches):
        # 跳过表头行（包含"调控维度"等）
        if "调控维度" in dim or "优化方向" in direction:
            continue

        # 提取数值幅度
        numeric_value = extract_numeric_from_magnitude(magnitude)
        unit = infer_unit_from_dimension(dim)

        rule = {
            "rule_id": f"{Path(report_path).stem}_strategy_{i}",
            "rule_type": "strategy",
            "name": f"{dim}策略",
            "content": logic,
            "numeric_value": numeric_value,
            "numeric_op": direction,  # 上调/下调/维持
            "numeric_unit": unit,
            "target_device": extract_device_from_dimension(dim),
            "source_file": report_path,
            "source_text": f"| {dim} | {direction} | {magnitude} | {logic} |"
        }
        rules.append(rule)

    return rules


def infer_unit_from_var_name(var_name: str) -> str:
    """
    从变量名推断单位
    """
    if "流量" in var_name:
        if "氨水" in var_name or "石灰浆" in var_name or "冷却水" in var_name or "蒸汽" in var_name:
            return "kg·h⁻¹"
        return "Nm³/h"
    if "风量" in var_name:
        return "Nm³/h"
    if "占比" in var_name or "比例" in var_name:
        return "无量纲"
    if "行程" in var_name:
        return "mm"
    return "未知单位"


def infer_unit_from_dimension(dimension: str) -> str:
    """
    从调控维度推断单位
    """
    if "风" in dimension and "流量" in dimension:
        return "Nm³/h"
    if "占比" in dimension:
        return "无量纲"
    if "行程" in dimension:
        return "mm"
    return "未知单位"


def extract_device_from_var_name(var_name: str) -> str:
    """
    从变量名提取设备名（最长前缀匹配）
    """
    # 简化版：直接返回变量名中的设备部分
    # 后续可以在csv_parser中使用device_vocab匹配
    if "8#炉" in var_name:
        # 提取"8#炉XXX"部分
        match = re.match(r"(8#炉[^位置行程占比流量]*)", var_name)
        if match:
            return match.group(1)
    if "一次风段" in var_name or "一次风至" in var_name:
        return "一次风母管"
    if "推料器" in var_name:
        return "8#炉推料器"
    if "炉排" in var_name:
        if "干燥" in var_name:
            return "干燥炉排"
        if "燃烧" in var_name:
            return "燃烧炉排"
        if "燃尽" in var_name or "燃烬" in var_name:
            return "燃尽炉排"
    return var_name  # 默认返回完整变量名


def extract_device_from_dimension(dimension: str) -> str:
    """
    从调控维度提取设备名
    """
    if "一次风" in dimension:
        return "8#炉一次风母管"
    if "二次风" in dimension:
        return "8#炉二次风母管"
    if "再循环" in dimension:
        return "8#炉烟气再循环"
    if "推料器" in dimension:
        return "8#炉推料器"
    if "干燥炉排" in dimension:
        return "干燥炉排"
    if "燃烧炉排" in dimension:
        return "燃烧炉排"
    if "燃尽炉排" in dimension:
        return "燃尽炉排"
    if "SCR" in dimension:
        return "SCR反应器"
    return dimension


def extract_numeric_from_magnitude(magnitude: str) -> float:
    """
    从幅度描述中提取数值
    例如："+3000 Nm³/h" → 3000.0
          "-3.0" → -3.0
          "0" → 0.0
    """
    match = re.search(r'([\d.]+)', magnitude)
    if match:
        return float(match.group(1))
    return None


def parse_single_report(report_path: str) -> List[Dict]:
    """
    解析单个报告文件，提取所有规则节点

    返回：
        OperationRule节点列表
    """
    print(f"解析报告: {report_path}")

    adjustment_rules = extract_adjustment_actions(report_path)
    label_rules = extract_diagnosis_labels(report_path)
    strategy_rules = extract_strategy_table(report_path)

    all_rules = adjustment_rules + label_rules + strategy_rules

    print(f"  提取调整记录: {len(adjustment_rules)}条")
    print(f"  提取工况标签: {len(label_rules)}条")
    print(f"  提取最优策略: {len(strategy_rules)}条")
    print(f"  总计: {len(all_rules)}条规则")

    return all_rules


def parse_all_reports(report_dir: str, limit: int = None) -> List[Dict]:
    """
    解析所有报告文件

    参数：
        report_dir: 报告目录路径
        limit: 限制解析数量（原型阶段用24）

    返回：
        所有报告的规则节点列表
    """
    report_files = sorted(Path(report_dir).glob("*_report.md"))
    if limit:
        report_files = report_files[:limit]

    all_rules = []
    for report_path in report_files:
        rules = parse_single_report(str(report_path))
        all_rules.extend(rules)

    print(f"\n总计提取规则: {len(all_rules)}条")
    return all_rules


# 测试用例
if __name__ == "__main__":
    report_path = "d:/项目/工业智能体/control_strategies/2025-03-03-10-00_report.md"
    rules = parse_single_report(report_path)

    print("\n示例规则（前5条）：")
    for rule in rules[:5]:
        print(f"  [{rule['rule_type']}] {rule['name']}")
        print(f"    内容: {rule['content']}")
        if rule['numeric_value']:
            print(f"    数值: {rule['numeric_op']} {rule['numeric_value']} {rule['numeric_unit']}")
        print(f"    目标设备: {rule['target_device']}")
        print(f"    原文: {rule['source_text'][:50]}...")