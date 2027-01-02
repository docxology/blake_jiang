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
# Preserve the curated summaries above this generated section.
import ast

marker = "<!-- generated model signatures -->"
lines = ["## Public model and rendering signatures", ""]
for path in sorted((ROOT / "src").rglob("*.py")):
    module = ast.parse(path.read_text(encoding="utf-8"))
    entries = []
    for node in module.body:
        if isinstance(node, ast.ClassDef) and not node.name.startswith("_"):
            entries.append(node.name)
            for method in node.body:
                if isinstance(method, (ast.FunctionDef, ast.AsyncFunctionDef)) and not method.name.startswith("_"):
                    entries.append(f"{node.name}.{method.name}({ast.unparse(method.args)})")
        elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and not node.name.startswith("_"):
            entries.append(f"{node.name}({ast.unparse(node.args)})")
    if entries:
        lines.extend([f"### `{path.relative_to(ROOT).as_posix()}`", ""])
        lines.extend(f"- `{entry}`" for entry in entries)
        lines.append("")
expected = source.partition(marker)[0].rstrip() + "\n\n" + marker + "\n\n" + "\n".join(lines)
if sys.argv[1:] == ["--write"]:
    index.write_text(expected, encoding="utf-8")
elif source != expected:
    raise SystemExit("API signatures changed. Run python scripts/check_api_docs.py --write")
print("docs/api/index.md OK")
