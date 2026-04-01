"""
CSV列名解析器
解析CSV表头，提取设备节点和传感器节点

功能：
1. 读取CSV表头（只读第一行）
2. 使用最长前缀匹配device_vocab拆解列名
3. 推断unit和var_type
4. 输出PhysicalDevice + SensorData + HAS_SENSOR边
"""

import pandas as pd
import re
from typing import List, Dict, Tuple
from pathlib import Path

from parsers.device_vocab import DEVICE_VOCAB, normalize_device_name, get_device_type


def parse_column_name(col_name: str) -> Tuple[str, str, str]:
    """
    解析CSV列名，提取设备名、位置修饰词、物理量名

    参数：
        col_name: CSV列名，如 "8#炉炉膛上部温度"

    返回：
        (device_name, position_modifier, metric_name)

    示例：
        "8#炉炉膛上部温度" → ("8#炉炉膛", "上部", "温度")
        "一次风至第一段炉排风量" → ("一次风段1", "", "风量")
    """
    # 最长前缀匹配设备词典
    matched_device = None
    remaining = col_name

    # 按设备名长度降序排序（最长优先匹配）
    sorted_devices = sorted(DEVICE_VOCAB.keys(), key=len, reverse=True)

    for device_name in sorted_devices:
        if col_name.startswith(device_name):
            matched_device = device_name
            remaining = col_name[len(device_name):].strip()
            break
        # 检查别名
        aliases = DEVICE_VOCAB[device_name].get("aliases", [])
        for alias in aliases:
            if col_name.startswith(alias):
                matched_device = device_name
                remaining = col_name[len(alias):].strip()
                break
        if matched_device:
            break

    if not matched_device:
        # 特殊情况：处理"一次风至第X段炉排风量"
        match = re.match(r"一次风至第([一二三四五六])段炉排风量", col_name)
        if match:
            segment_num = match.group(1)
            segment_map = {"一": "1", "二": "2", "三": "3", "四": "4", "五": "5", "六": "6"}
            matched_device = f"一次风段{segment_map[segment_num]}"
            remaining = "风量"
        else:
            # 未匹配到设备，返回原始列名作为metric
            return ("未知设备", "", col_name)

    # 提取位置修饰词（上部/中间/下部/入口/出口等）
    position_keywords = ["上部", "中间", "下部", "入口", "出口", "催化剂层"]
    position_modifier = ""
    for pos in position_keywords:
        if remaining.startswith(pos):
            position_modifier = pos
            remaining = remaining[len(pos):].strip()
            break

    # 剩余部分为物理量名
    metric_name = remaining

    return (matched_device, position_modifier, metric_name)


def infer_unit(metric_name: str, col_name: str) -> str:
    """
    推断物理量的单位

    常见单位映射：
    - 温度 → ℃
    - 氧量/SO2/NOx → % 或 mg·m⁻³
    - 流量 → t·h⁻¹ 或 Nm³/h
    - 料层厚度 → mm
    - 行程 → mm 或无量纲
    - 比例/占比 → 无量纲
    - 位置/速度 → 无量纲
    """
    # 明确单位关键词
    if "温度" in metric_name or "烟温" in metric_name:
        return "℃"
    if "氧量" in metric_name and "烟气" in col_name:
        return "%"
    if "SO2" in metric_name or "NOx" in metric_name:
        if "折算值" in col_name:
            return "mg·m⁻³"
        return "%"
    if "流量" in metric_name:
        if "蒸汽" in col_name or "氨水" in col_name or "石灰浆" in col_name or "冷却水" in col_name:
            return "kg·h⁻¹"
        return "Nm³/h"
    if "风量" in metric_name:
        return "Nm³/h"
    if "料层厚度" in metric_name or "厚度" in metric_name:
        return "mm"
    if "行程" in metric_name:
        return "mm"
    if "占比" in metric_name or "比例" in metric_name:
        return "无量纲"
    if "位置" in metric_name or "速度" in metric_name:
        return "无量纲"

    return "未知单位"


def infer_var_type(col_name: str) -> str:
    """
    推断变量类型：state_var（状态变量）/ control_var（操作变量）/ derived（派生变量）

    状态变量：设备运行状态测量值（温度、流量、厚度等）
    操作变量：可调节的操作参数（行程、占比、速度等）
    派生变量：计算得出的衍生指标（比例、总和等）
    """
    # 操作变量关键词
    if any(kw in col_name for kw in ["行程", "占比", "速度", "位置"]):
        return "control_var"

    # 派生变量关键词（计算值）
    if any(kw in col_name for kw in ["计算值", "比例", "总和"]):
        return "derived"

    # 默认为状态变量
    return "state_var"


def parse_csv_header(csv_path: str) -> List[Dict]:
    """
    解析CSV表头，返回传感器节点列表

    参数：
        csv_path: CSV文件路径

    返回：
        传感器节点列表，每个节点包含：
        {
            "sensor_id": str,
            "sensor_name": str,
            "full_col_name": str,
            "device_id": str,
            "device_name": str,
            "position": str,
            "metric_name": str,
            "unit": str,
            "var_type": str,
            "source_file": str
        }
    """
    # 只读表头（第一行）
    df = pd.read_csv(csv_path, nrows=0)
    columns = df.columns.tolist()

    # 排除time列
    columns = [col for col in columns if col != "time"]

    sensor_nodes = []

    for col_name in columns:
        device_name, position, metric_name = parse_column_name(col_name)
        unit = infer_unit(metric_name, col_name)
        var_type = infer_var_type(col_name)

        # 标准化设备名（用于生成device_id）
        canonical_device_name = normalize_device_name(device_name)

        # 生成传感器ID（使用完整列名）
        sensor_id = col_name.replace("/", "_").replace(" ", "_")

        sensor_node = {
            "sensor_id": sensor_id,
            "sensor_name": metric_name,
            "full_col_name": col_name,
            "device_id": canonical_device_name,
            "device_name": canonical_device_name,
            "position": position,
            "metric_name": metric_name,
            "unit": unit,
            "var_type": var_type,
            "source_file": csv_path
        }

        sensor_nodes.append(sensor_node)

    return sensor_nodes


def extract_devices_from_sensors(sensor_nodes: List[Dict]) -> List[Dict]:
    """
    从传感器节点列表中提取设备节点（去重）

    返回：
        设备节点列表，每个节点包含：
        {
            "device_id": str,
            "device_name": str,
            "device_type": str,
            "source_file": str
        }
    """
    # 按device_id去重
    device_map = {}
    for sensor in sensor_nodes:
        device_id = sensor["device_id"]
        if device_id not in device_map:
            device_map[device_id] = {
                "device_id": device_id,
                "device_name": device_id,
                "device_type": get_device_type(device_id),
                "source_file": sensor["source_file"]
            }

    return list(device_map.values())


def generate_has_sensor_relations(sensor_nodes: List[Dict]) -> List[Dict]:
    """
    生成HAS_SENSOR关系（设备→传感器）

    返回：
        关系列表，每个关系包含：
        {
            "from_id": str (device_id),
            "to_id": str (sensor_id),
            "rel_type": "HAS_SENSOR"
        }
    """
    relations = []
    for sensor in sensor_nodes:
        relations.append({
            "from_id": sensor["device_id"],
            "to_id": sensor["sensor_id"],
            "rel_type": "HAS_SENSOR"
        })
    return relations


def parse_all_csv_files(csv_dir: str) -> Tuple[List[Dict], List[Dict], List[Dict]]:
    """
    解析所有CSV文件的表头（只需解析一个，表头相同）

    参数：
        csv_dir: CSV目录路径

    返回：
        (device_nodes, sensor_nodes, has_sensor_relations)
    """
    csv_files = list(Path(csv_dir).glob("*.csv"))
    if not csv_files:
        raise ValueError(f"CSV目录中没有文件: {csv_dir}")

    # 只解析第一个CSV文件（表头相同）
    first_csv = str(csv_files[0])
    print(f"解析CSV表头: {first_csv}")

    sensor_nodes = parse_csv_header(first_csv)
    device_nodes = extract_devices_from_sensors(sensor_nodes)
    has_sensor_relations = generate_has_sensor_relations(sensor_nodes)

    print(f"提取设备节点: {len(device_nodes)}个")
    print(f"提取传感器节点: {len(sensor_nodes)}个")
    print(f"生成HAS_SENSOR关系: {len(has_sensor_relations)}条")

    return device_nodes, sensor_nodes, has_sensor_relations


# 测试用例
if __name__ == "__main__":
    import sys
    sys.path.append("d:/项目/工业智能体/knowledge_graph")

    csv_dir = "d:/项目/工业智能体/batch_output/history_csv"
    devices, sensors, relations = parse_all_csv_files(csv_dir)

    print("\n设备节点示例:")
    for device in devices[:5]:
        print(f"  {device['device_name']} ({device['device_type']})")

    print("\n传感器节点示例:")
    for sensor in sensors[:5]:
        print(f"  {sensor['full_col_name']}")
        print(f"    设备: {sensor['device_name']}, 位置: {sensor['position']}, 物理量: {sensor['metric_name']}")
        print(f"    单位: {sensor['unit']}, 类型: {sensor['var_type']}")