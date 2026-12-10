from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

POLICY_DIR = BASE_DIR / "Knowledge_Base" / "policies"

CHUNK_SIZE = 500
CHUNK_OVERLAP = 50

TOP_K = 3