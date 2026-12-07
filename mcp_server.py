#!/usr/bin/env python3
"""薄包装：python3 mcp_server.py（stdio）— 实际逻辑在 zongyuan_root_sync.server。"""
import sys
from pathlib import Path

_src = Path(__file__).resolve().parent / "src"
sys.path.insert(0, str(_src))

from zongyuan_root_sync.server import main  # noqa: E402

if __name__ == "__main__":
    raise SystemExit(main())
