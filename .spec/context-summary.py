#!/usr/bin/env python3
"""Context Summary — genera un resumen token-eficiente del proyecto.

Uso:
    python .spec/context-summary.py         # escribe .spec/context-summary.md
    python .spec/context-summary.py --stdout # imprime en consola

Output: ~500-1000 tokens, suficiente para que un agente AI se ponga al día.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path


_CHANGE_ID_RE = re.compile(r'^\*\s*\*Change\s*IDs?\*:\s*(.+?)\s*$', re.IGNORECASE)
_STATUS_RE = re.compile(r'^\*\s*\*Status\*:\s*(.+?)\s*$', re.IGNORECASE)
_SOURCE_RE = re.compile(r'^\*\s*\*Source\s*brief\*:\s*(.+?)\s*$', re.IGNORECASE)
_MODULE_RE = re.compile(r'^\*\s*\*Affected\s*modules\*:\s*(.+?)\s*$', re.IGNORECASE)


def _parse_field(text: str, pattern: re.Pattern) -> str:
    for line in text.splitlines():
        for fmt in (line, re.sub(r'^\*\s+', '', line)):
            m = pattern.match(fmt)
            if m:
                return m.group(1).strip()
    return ""


def _parse_change_ids(text: str) -> list[str]:
    raw = _parse_field(text, _CHANGE_ID_RE)
    return [c.strip() for c in re.split(r'[,;]\s*', raw) if c.strip()] if raw else []


def _get_name(file: Path) -> str:
    return file.stem


def _load_docs(directory: Path) -> list[dict]:
    docs = []
    if not directory.is_dir():
        return docs
    for f in sorted(directory.iterdir()):
        if f.suffix == ".md" and f.name not in ("README.md", ".gitkeep"):
            text = f.read_text(encoding="utf-8", errors="replace")
            cids = _parse_change_ids(text)
            status = _parse_field(text, _STATUS_RE)
            source = _parse_field(text, _SOURCE_RE)
            module = _parse_field(text, _MODULE_RE)
            docs.append({
                "file": _get_name(f),
                "change_ids": cids,
                "status": status.lower() if status else "",
                "source": source,
                "module": module,
            })
    return docs


def _count_tokens(text: str) -> int:
    return len(text.split())


def build_summary(root: Path) -> str:
    spec_hub = root / ".spec" / ".spec-hub"
    lines: list[str] = []

    # 1. Proyecto
    project_file = spec_hub / "project.md"
    if project_file.is_file():
        text = project_file.read_text(encoding="utf-8", errors="replace")
        name = _parse_field(text, re.compile(r'Name:\s*(.+?)$', re.MULTILINE))
        backend = _parse_field(text, re.compile(r'Backend:\s*(.+?)$', re.MULTILINE))
        frontend = _parse_field(text, re.compile(r'Frontend:\s*(.+?)$', re.MULTILINE))
        tmpl = _parse_field(text, re.compile(r'Template:\s*(.+?)$', re.MULTILINE))
        lines.append(f"## Project: {name}")
        lines.append(f"- Stack: {backend} + {frontend} | Template: {tmpl}")
    else:
        lines.append("## Project: (unknown)")

    lines.append("")

    # 2. Session
    session_file = root / ".spec" / "current-session.md"
    if session_file.is_file():
        text = session_file.read_text(encoding="utf-8", errors="replace")
        cid = _parse_field(text, _CHANGE_ID_RE)
        step = _parse_field(text, re.compile(r'\*Workflow\s*step\*:\s*(.+?)$', re.IGNORECASE))
        last_action = _parse_field(text, re.compile(r'\*Last\s*action\*:\s*(.+?)$', re.IGNORECASE))
        last_commit = _parse_field(text, re.compile(r'\*Last\s*commit\*:\s*(.+?)$', re.IGNORECASE))
        next_action = _parse_field(text, re.compile(r'\*Next\s*action\*:\s*(.+?)$', re.IGNORECASE))
        lines.append(f"## Session: {cid}")
        lines.append(f"- Step: {step} | Last: {last_action} ({last_commit})")
        lines.append(f"- Next: {next_action}")
    lines.append("")

    # 3. Proposals activas
    proposals = _load_docs(spec_hub / "proposals")
    tasks = _load_docs(spec_hub / "tasks")
    stables = _load_docs(spec_hub / "stable")

    active = [p for p in proposals if p["status"] in ("draft", "approved", "ready-for-implementation")]
    if active:
        lines.append(f"## Proposals ({len(active)} active)")
        for p in active:
            cids = ", ".join(p["change_ids"]) if p["change_ids"] else "-"
            lines.append(f"- {cids} | {p['status']} | {p['module']}")
        lines.append("")

    # 4. Últimos cambios
    changes_dir = spec_hub / "changes"
    change_files = sorted(changes_dir.glob("CHG-*.md")) if changes_dir.is_dir() else []
    if change_files:
        lines.append(f"## Changes (last {min(3, len(change_files))})")
        for cf in change_files[-3:]:
            text = cf.read_text(encoding="utf-8", errors="replace")
            cid_line = ""
            for line in text.splitlines():
                if "Change ID" in line:
                    cid_line = line.strip()
                    break
            lines.append(f"- {cf.stem}")
        lines.append("")

    # 5. Brief
    brief_dir = spec_hub / "client-brief"
    if brief_dir.is_dir():
        brief_files = sorted(brief_dir.glob("*.md"))
        if brief_files:
            bf = brief_files[-1]
            text = bf.read_text(encoding="utf-8", errors="replace")
            problem = _parse_field(text, re.compile(r'>\s*(.+?)$', re.MULTILINE))
            lines.append(f"## Brief")
            lines.append(f"- File: {bf.name}")
            if problem:
                lines.append(f"- Core: {problem[:200]}")
            lines.append("")

    # 6. Templates
    lines.append("## Templates: blank, demo_login, demo_console, demo_existing, demo_jira")
    lines.append("")

    # 7. Comandos
    lines.append("## Commands: /brief read, /brief expand, /proposal create, /task split, /stable update, /module new, /implement, /verify, /complete, /commit suggest")
    lines.append("")

    # 8. Pre-implement check
    lines.append("## Pre-implement: python .spec/check-pre-implement.py")
    lines.append("")

    return "\n".join(lines)


def main() -> int:
    root = Path.cwd()
    summary = build_summary(root)

    if "--stdout" in sys.argv:
        print(summary)
    else:
        out = root / ".spec" / "context-summary.md"
        out.write_text(summary, encoding="utf-8")
        tokens = _count_tokens(summary)
        print(f"context-summary.md written ({tokens} tokens)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
