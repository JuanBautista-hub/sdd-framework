#!/usr/bin/env python3
"""Pre-Implementation Check — valida el orden SDD antes de implementar.

Uso:
    python .spec/check-pre-implement.py          # desde raíz del workspace

Errorlevel 0 → flujo SDD correcto
Errorlevel 1 → hay violaciones (proposal/tasks/stable faltantes o desorden)
"""

from __future__ import annotations

import re
import sys
from pathlib import Path


_CHANGE_ID_RE = re.compile(r'^\*\s*\*Change\s*IDs?\*:\s*(.+?)\s*$', re.IGNORECASE)
_STATUS_RE = re.compile(r'^\*\s*\*Status\*:\s*(.+?)\s*$', re.IGNORECASE)


def _parse_change_ids(text: str) -> list[str]:
    for line in text.splitlines():
        m = _CHANGE_ID_RE.match(line)
        if m:
            raw = m.group(1)
            return [cid.strip() for cid in re.split(r'[,;]\s*', raw) if cid.strip()]
    return []


def _parse_status(text: str) -> str:
    for line in text.splitlines():
        m = _STATUS_RE.match(line)
        if m:
            return m.group(1).strip().lower()
    return ""


def _load_docs(directory: Path) -> dict[str, dict[str, str]]:
    docs: dict[str, dict[str, str]] = {}
    if not directory.is_dir():
        return docs
    for f in sorted(directory.iterdir()):
        if f.suffix == ".md" and f.name != "README.md" and f.name != ".gitkeep":
            text = f.read_text(encoding="utf-8", errors="replace")
            cids = _parse_change_ids(text)
            status = _parse_status(text)
            if cids:
                meta = {"status": status, "file": f.name}
                for cid in cids:
                    docs[cid] = meta
    return docs


def _valid_status(status: str) -> bool:
    return status in ("approved", "implementation-completed", "ready-for-implementation")


def main() -> int:
    root = Path.cwd()
    spec_hub = root / ".spec" / ".spec-hub"

    proposals = _load_docs(spec_hub / "proposals")
    tasks = _load_docs(spec_hub / "tasks")
    stables = _load_docs(spec_hub / "stable")

    errors: list[str] = []

    all_ids = set(proposals) | set(tasks) | set(stables)

    for cid in sorted(all_ids):
        p = proposals.get(cid)
        t = tasks.get(cid)
        s = stables.get(cid)

        # Si cualquiera de los 3 está "approved" o más, los otros deben existir
        has_approved = any(
            m and _valid_status(m["status"]) for m in (p, t, s)
        )

        if not has_approved:
            continue

        # Verificar que los 3 existen
        if not p:
            errors.append(f"[{cid}] Proposal missing — but tasks/stable exist")
        if not t:
            errors.append(f"[{cid}] Tasks missing — but proposal/stable exist")
        if not s:
            errors.append(f"[{cid}] Stable missing — but proposal/tasks exist")

        # Verificar orden
        if p and t and s:
            p_st = p["status"]
            t_st = t["status"]
            s_st = s["status"]

            # Si stable está aprobado, tasks debe estarlo también
            if s_st in ("approved", "implementation-completed") and t_st not in ("approved", "ready-for-implementation", "implementation-completed"):
                errors.append(f"[{cid}] Stable is '{s_st}' but tasks is '{t_st}' — tasks must be approved first")

            if t_st in ("approved", "ready-for-implementation", "implementation-completed") and p_st not in ("approved", "implementation-completed"):
                errors.append(f"[{cid}] Tasks is '{t_st}' but proposal is '{p_st}' — proposal must be approved first")

    if errors:
        print("PRE-IMPLEMENT CHECK FAILED")
        print("-" * 40)
        for err in errors:
            print(f"  x {err}")
        print("-" * 40)
        print(f"{len(errors)} violation(s) found. Fix before implementing.")
        return 1

    print("PRE-IMPLEMENT CHECK PASSED")
    print("  + All proposals -> tasks -> stable are aligned and in order.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
