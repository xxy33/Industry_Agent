"""
工业知识图谱系统配置文件
包含Neo4j连接参数和数据源路径
"""

# Neo4j连接参数
NEO4J_URI = "bolt://localhost:7687"
NEO4J_USER = "neo4j"
NEO4J_PASSWORD = "123456789"

# 数据源路径（自动定位到项目根目录）
import os as _os
PROJECT_ROOT = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))

# CSV文件路径（运行数据）
CSV_PATH = f"{PROJECT_ROOT}/batch_output/history_csv"

# 诊断报告路径（Markdown格式）
REPORT_PATH = f"{PROJECT_ROOT}/control_strategies"

# 政策标准路径
STANDARD_PATH = f"{PROJECT_ROOT}/policy&standard/standard"
POLICY_PATH = f"{PROJECT_ROOT}/policy&standard/policy"

# 学术论文路径（二期扩展时使用）
PAPER_CN_PATH = f"{PROJECT_ROOT}/incpapers/cn"
PAPER_EN_PATH = f"{PROJECT_ROOT}/incpapers/en"