#!/usr/bin/env python3
"""Verify docs/api/index.md exists and mentions public package modules."""
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[1]
index=ROOT/"docs"/"api"/"index.md"
if not index.is_file() or not index.read_text().strip():
    print("docs/api/index.md missing or empty", file=sys.stderr); raise SystemExit(1)
source=index.read_text(encoding="utf-8")
modules=[p.stem for p in (ROOT/"src").glob("*") if p.is_dir() and (p/"__init__.py").exists()]
missing=[m for m in modules if m not in source]
if missing:
    print("API index does not mention: "+", ".join(missing), file=sys.stderr); raise SystemExit(1)
print("docs/api/index.md OK")
