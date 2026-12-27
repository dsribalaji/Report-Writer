"""Make the repo root importable so `pytest tests/` resolves `utils.*`."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
