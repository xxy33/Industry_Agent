import os
from pathlib import Path

# ============================================================
# LLM Configuration (OpenAI-compatible API)
# 支持 Anthropic / OpenAI / DeepSeek / 本地 Ollama 等任何兼容接口
# ============================================================
LLM_BASE_URL = os.environ.get("LLM_BASE_URL", "https://api.anthropic.com/v1")
LLM_API_KEY = os.environ.get("LLM_API_KEY", os.environ.get("ANTHROPIC_API_KEY", ""))
LLM_MODEL_NAME = os.environ.get("LLM_MODEL_NAME", "claude-sonnet-4-20250514")

# Data paths
PROJECT_ROOT = Path(__file__).parent.parent
CONTROL_STRATEGIES_DIR = PROJECT_ROOT / "control_strategies"
HISTORY_CSV_DIR = PROJECT_ROOT / "batch_output" / "history_csv"
FUTURE_CSV_DIR = PROJECT_ROOT / "batch_output" / "future_csv"
STANDARDS_DIR = PROJECT_ROOT / "policy&standard" / "standard"
POLICY_DIR = PROJECT_ROOT / "policy&standard" / "policy"

# Neo4j Knowledge Graph
NEO4J_URI = os.environ.get("NEO4J_URI", "bolt://localhost:7687")
NEO4J_USER = os.environ.get("NEO4J_USER", "neo4j")
NEO4J_PASSWORD = os.environ.get("NEO4J_PASSWORD", "123456789")

# Index paths
INDEX_DIR = Path(__file__).parent / "index_cache"

# Debate settings
MAX_DEBATE_ROUNDS = 5
DEADLOCK_SEVERITY_THRESHOLD = 0.7
MIN_ROUNDS_FOR_DEADLOCK = 3
