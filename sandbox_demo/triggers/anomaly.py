"""异常信号检测 — 从CSV数据中检测异常工况"""

import pandas as pd
from pathlib import Path
from sandbox_demo.config import HISTORY_CSV_DIR

ANOMALY_RULES = {
    "炉温骤降": {
        "column": "8#炉炉膛上部温度",
        "condition": lambda v: v < 850,
        "description": "炉膛温度低于850°C安全红线",
    },
    "氧量飙升": {
        "column": "8#炉省煤器出口烟气氧量",
        "condition": lambda v: v > 8.0,
        "description": "烟气氧量超过8%，可能存在风大火虚",
    },
    "蒸汽偏低": {
        "column": "8#炉出口蒸汽流量",
        "condition": lambda v: v < 70,
        "description": "蒸汽流量低于70 t/h，燃烧严重不足",
    },
    "SO2预警": {
        "column": "8#炉烟囱出口烟气SO2折算值",
        "condition": lambda v: v > 60,
        "description": "SO2接近排放限值（80 mg/m³）的75%",
    },
    "NOx预警": {
        "column": "8#炉烟囱出口烟气NOx折算值",
        "condition": lambda v: v > 200,
        "description": "NOx接近排放限值（250 mg/m³）的80%",
    },
    "料层堆积": {
        "column": "8#炉炉排中间垃圾料层厚度",
        "condition": lambda v: v > 260,
        "description": "中部料层厚度超过260mm，物料严重堆积",
    },
}


def check_anomalies_from_csv(csv_path: str | Path) -> list[dict]:
    """从CSV文件检测异常信号"""
    df = pd.read_csv(csv_path)
    last_row = df.iloc[-1]

    anomalies = []
    for name, rule in ANOMALY_RULES.items():
        col = rule["column"]
        if col in df.columns:
            value = last_row[col]
            if rule["condition"](value):
                anomalies.append({
                    "name": name,
                    "column": col,
                    "value": round(value, 2),
                    "description": rule["description"],
                })
    return anomalies


def get_latest_csv() -> Path | None:
    """获取最新的历史CSV文件"""
    csv_files = sorted(HISTORY_CSV_DIR.glob("*.csv"))
    return csv_files[-1] if csv_files else None


def format_anomaly_trigger(anomalies: list[dict], csv_data: dict = None) -> str:
    """格式化异常信号为触发描述"""
    if not anomalies:
        return "当前工况正常，无异常检测到。"

    parts = ["检测到以下异常信号：\n"]
    for a in anomalies:
        parts.append(f"- **{a['name']}**: {a['description']}（当前值: {a['value']}）")

    if csv_data:
        parts.append("\n\n当前关键参数：")
        key_params = [
            ("炉膛温度", csv_data.get("8#炉炉膛上部温度")),
            ("烟气氧量", csv_data.get("8#炉省煤器出口烟气氧量")),
            ("蒸汽流量", csv_data.get("8#炉出口蒸汽流量")),
            ("SO2", csv_data.get("8#炉烟囱出口烟气SO2折算值")),
            ("NOx", csv_data.get("8#炉烟囱出口烟气NOx折算值")),
            ("上部料层", csv_data.get("8#炉炉排上部垃圾料层厚度")),
            ("中部料层", csv_data.get("8#炉炉排中间垃圾料层厚度")),
            ("下部料层", csv_data.get("8#炉炉排下部垃圾料层厚度")),
            ("一次风总量", csv_data.get("8#炉一次风母管流量")),
            ("二次风总量", csv_data.get("8#炉二次风母管流量")),
        ]
        for name, val in key_params:
            if val is not None:
                parts.append(f"- {name}: {round(val, 2)}")

    return "\n".join(parts)


# Pre-built demo scenarios
DEMO_SCENARIOS = {
    "料层堆积+炉温偏低": (
        "检测到以下异常信号：\n"
        "- **料层堆积**: 中部料层厚度超过260mm，物料严重堆积（当前值: 283.5）\n"
        "- **蒸汽偏低**: 蒸汽流量低于70 t/h，燃烧严重不足（当前值: 68.2）\n"
        "- **氧量飙升**: 烟气氧量超过8%，可能存在风大火虚（当前值: 8.3）\n\n"
        "当前关键参数：\n"
        "- 炉膛温度: 872.5°C\n"
        "- 烟气氧量: 8.3%\n"
        "- 蒸汽流量: 68.2 t/h\n"
        "- SO2: 42.3 mg/m³\n"
        "- NOx: 156.7 mg/m³\n"
        "- 上部料层: 245.6 mm\n"
        "- 中部料层: 283.5 mm\n"
        "- 下部料层: 312.8 mm\n"
        "- 一次风总量: 125,000 Nm³/h\n"
        "- 二次风总量: 6,200 Nm³/h"
    ),
    "极端工况-排放与炉况双重危机": (
        "检测到以下异常信号：\n"
        "- **炉温骤降**: 炉膛温度低于850°C安全红线（当前值: 823.1）\n"
        "- **SO2预警**: SO2接近排放限值的75%（当前值: 68.5）\n"
        "- **NOx预警**: NOx接近排放限值的80%（当前值: 218.3）\n"
        "- **蒸汽偏低**: 蒸汽流量严重不足（当前值: 58.7）\n\n"
        "当前关键参数：\n"
        "- 炉膛温度: 823.1°C（低于850红线！）\n"
        "- 烟气氧量: 9.1%\n"
        "- 蒸汽流量: 58.7 t/h\n"
        "- SO2: 68.5 mg/m³（接近80限值）\n"
        "- NOx: 218.3 mg/m³（接近250限值）\n"
        "- 上部料层: 198.3 mm\n"
        "- 中部料层: 215.6 mm\n"
        "- 下部料层: 267.9 mm\n"
        "- 一次风总量: 98,000 Nm³/h\n"
        "- 二次风总量: 4,500 Nm³/h\n"
        "- 推料器行程: 750 mm（高速进料中）\n"
        "- SNCR氨水流量: 0.15 t/h（接近上限）"
    ),
}

# Pre-built demo scenarios for requirement mode
DEMO_SCENARIOS_REQUIREMENT = {
    "优化蒸汽产率至90t/h": (
        "工程师生产需求：将蒸汽产率从当前82 t/h 提升至 90 t/h\n\n"
        "当前关键参数（工况稳定）：\n"
        "- 炉膛温度: 948.2°C\n"
        "- 烟气氧量: 5.1%\n"
        "- 蒸汽流量: 82.3 t/h\n"
        "- SO2: 35.6 mg/m³\n"
        "- NOx: 142.8 mg/m³\n"
        "- 上部料层: 195.2 mm\n"
        "- 中部料层: 210.8 mm\n"
        "- 下部料层: 185.6 mm\n"
        "- 一次风总量: 105,000 Nm³/h\n"
        "- 二次风总量: 12,500 Nm³/h\n"
        "- 推料器行程: 580 mm\n\n"
        "约束条件：排放必须持续达标，炉况不能出现大幅波动。"
    ),
    "降低氨水消耗": (
        "工程师生产需求：降低SNCR/SCR氨水消耗量，当前用量偏高导致运行成本上升\n\n"
        "当前关键参数：\n"
        "- 炉膛温度: 935.7°C\n"
        "- 烟气氧量: 5.8%\n"
        "- 蒸汽流量: 84.1 t/h\n"
        "- SO2: 28.3 mg/m³\n"
        "- NOx: 188.5 mg/m³\n"
        "- SNCR氨水流量: 0.12 t/h（偏高）\n"
        "- SCR氨水流量: 85.6 L/h（偏高）\n"
        "- 一次风总量: 110,000 Nm³/h\n"
        "- 二次风总量: 14,200 Nm³/h\n"
        "- 烟气再循环流量: 12,500 Nm³/h\n\n"
        "约束条件：NOx排放必须低于250 mg/m³（当前188.5），降低氨水的同时不能导致NOx超标。"
    ),
}
