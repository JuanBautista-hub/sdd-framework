from __future__ import annotations

import re
from pathlib import Path


_CHANGE_ID_RE = re.compile(r'^\*\s*\*Change\s*ID\*:\s*([a-z0-9]+(?:-[a-z0-9]+)*)\s*$', re.IGNORECASE)
_STATUS_RE = re.compile(r'^\*\s*\*Status\*:\s*(.+?)\s*$', re.IGNORECASE)
_SOURCE_BRIEF_RE = re.compile(r'^\*\s*\*Source\s*brief\*:\s*(.+?)\s*$', re.IGNORECASE)
_AFFECTED_MODULES_RE = re.compile(r'^\*\s*\*Affected\s*modules\*:\s*(.+?)\s*$', re.IGNORECASE)
_EXPECTED_CODE_PATHS_RE = re.compile(r'^\*\s*\*Expected\s*code\s*paths\*:\s*(.+?)\s*$', re.IGNORECASE)
_PROPOSAL_PATH_RE = re.compile(r'^\*\s*\*Proposal\s*path\*:\s*(.+?)\s*$', re.IGNORECASE)
_STABLE_PATH_RE = re.compile(r'^\*\s*\*Stable\s*path\*:\s*(.+?)\s*$', re.IGNORECASE)
_TARGET_CODE_PATHS_RE = re.compile(r'^\*\s*\*Target\s*code\s*paths\*:\s*(.+?)\s*$', re.IGNORECASE)
_TASKS_PATH_RE = re.compile(r'^\*\s*\*Tasks\s*path\*:\s*(.+?)\s*$', re.IGNORECASE)
_BOUND_CODE_PATHS_RE = re.compile(r'^\*\s*\*Bound\s*code\s*paths\*:\s*(.+?)\s*$', re.IGNORECASE)


def _parse_metadata(text: str) -> dict[str, str]:
    meta: dict[str, str] = {}
    for line in text.splitlines():
        m = _CHANGE_ID_RE.match(line)
        if m:
            meta["change_id"] = m.group(1)
        m = _STATUS_RE.match(line)
        if m:
            meta["status"] = m.group(1).strip()
        m = _SOURCE_BRIEF_RE.match(line)
        if m:
            meta["source_brief"] = m.group(1).strip()
        m = _AFFECTED_MODULES_RE.match(line)
        if m:
            meta["affected_modules"] = m.group(1).strip()
        m = _EXPECTED_CODE_PATHS_RE.match(line)
        if m:
            meta["expected_code_paths"] = m.group(1).strip()
        m = _PROPOSAL_PATH_RE.match(line)
        if m:
            meta["proposal_path"] = m.group(1).strip()
        m = _STABLE_PATH_RE.match(line)
        if m:
            meta["stable_path"] = m.group(1).strip()
        m = _TARGET_CODE_PATHS_RE.match(line)
        if m:
            meta["target_code_paths"] = m.group(1).strip()
        m = _TASKS_PATH_RE.match(line)
        if m:
            meta["tasks_path"] = m.group(1).strip()
        m = _BOUND_CODE_PATHS_RE.match(line)
        if m:
            meta["bound_code_paths"] = m.group(1).strip()
    return meta


def _rel_path(root: Path, target: Path) -> str:
    try:
        return str(target.relative_to(root)).replace("\\", "/")
    except ValueError:
        return str(target)


class Result:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def ok(self) -> bool:
        return len(self.errors) == 0


def validate_spec_traceability(root: Path) -> Result:
    result = Result()

    if not root.is_dir():
        result.errors.append(f"{root} -> root directory does not exist")
        return result

    readme = root / "SDD-README.md"
    if not readme.exists():
        result.warnings.append(f"{readme} -> SDD-README.md not found (expected for framework projects)")

    spec_hub = root / ".spec-hub"
    if not spec_hub.is_dir():
        result.errors.append(f"{spec_hub} -> .spec-hub directory not found")
        return result

    brief_dir = spec_hub / "client-brief"
    proposals_dir = spec_hub / "proposals"
    tasks_dir = spec_hub / "tasks"
    stable_dir = spec_hub / "stable"
    rules_dir = spec_hub / "business-rules"

    has_rules_dir = rules_dir.is_dir()
    has_brief_dir = brief_dir.is_dir()
    has_proposals_dir = proposals_dir.is_dir()
    has_tasks_dir = tasks_dir.is_dir()
    has_stable_dir = stable_dir.is_dir()

    if not has_brief_dir:
        result.warnings.append(f"{brief_dir} -> client-brief directory not found, cross-references to brief cannot be validated")
    if not has_proposals_dir:
        result.errors.append(f"{proposals_dir} -> proposals directory not found")
    if not has_tasks_dir:
        result.errors.append(f"{tasks_dir} -> tasks directory not found")
    if not has_stable_dir:
        result.errors.append(f"{stable_dir} -> stable directory not found")

    if has_rules_dir:
        _check_framework_coherence(result, root, rules_dir)

    proposal_files: dict[str, Path] = {}
    task_files: dict[str, Path] = {}
    stable_files: dict[str, Path] = {}
    brief_files: list[Path] = []

    if has_brief_dir:
        for f in sorted(brief_dir.iterdir()):
            if f.suffix == ".md":
                brief_files.append(f)

    if has_proposals_dir:
        for f in proposals_dir.iterdir():
            if f.suffix == ".md":
                text = f.read_text(encoding="utf-8")
                meta = _parse_metadata(text)
                cid = meta.get("change_id")
                if cid:
                    proposal_files[cid] = f
                _validate_proposal_doc(result, root, f, text, meta, brief_files)

    if has_tasks_dir:
        for f in tasks_dir.iterdir():
            if f.suffix == ".md":
                text = f.read_text(encoding="utf-8")
                meta = _parse_metadata(text)
                cid = meta.get("change_id")
                if cid:
                    task_files[cid] = f
                _validate_task_doc(result, root, f, text, meta, proposal_files)

    if has_stable_dir:
        for f in stable_dir.iterdir():
            if f.suffix == ".md":
                text = f.read_text(encoding="utf-8")
                meta = _parse_metadata(text)
                cid = meta.get("change_id")
                if cid:
                    stable_files[cid] = f
                _validate_stable_doc(result, root, f, text, meta, proposal_files, task_files)

    for cid, pfile in proposal_files.items():
        tfile = task_files.get(cid)
        sfile = stable_files.get(cid)
        rel_p = _rel_path(root, pfile)
        if tfile is None:
            result.warnings.append(f"{rel_p} -> Change ID '{cid}' has no corresponding tasks file")
        if sfile is None:
            result.warnings.append(f"{rel_p} -> Change ID '{cid}' has no corresponding stable file")

    for cid, tfile in task_files.items():
        rel_t = _rel_path(root, tfile)
        if cid not in proposal_files:
            result.errors.append(f"{rel_t} -> Rule 11 violation: task references Change ID '{cid}' but no matching proposal found")

    for cid, sfile in stable_files.items():
        rel_s = _rel_path(root, sfile)
        if cid not in proposal_files:
            result.errors.append(f"{rel_s} -> Rule 10 violation: stable references Change ID '{cid}' but no proposal found")
        if cid not in task_files:
            result.errors.append(f"{rel_s} -> Rule 10 violation: stable references Change ID '{cid}' but no tasks found")

    return result


def _check_framework_coherence(result: Result, root: Path, rules_dir: Path) -> None:
    for f in rules_dir.iterdir():
        if f.suffix != ".md":
            continue
        text = f.read_text(encoding="utf-8")
        lines_lower = text.lower()

        if "proposal" in lines_lower and "tasks" in lines_lower and "stable" in lines_lower:
            has_props = (root / ".spec-hub" / "proposals").is_dir()
            has_tasks = (root / ".spec-hub" / "tasks").is_dir()
            has_stable = (root / ".spec-hub" / "stable").is_dir()
            if not has_props:
                result.warnings.append(f"{_rel_path(root, f)} -> mentions proposal but proposals/ directory is missing")
            if not has_tasks:
                result.warnings.append(f"{_rel_path(root, f)} -> mentions tasks but tasks/ directory is missing")
            if not has_stable:
                result.warnings.append(f"{_rel_path(root, f)} -> mentions stable but stable/ directory is missing")

        if re.search(r'(?:client.brief|brief/)', lines_lower):
            if not (root / ".spec-hub" / "client-brief").is_dir():
                result.warnings.append(f"{_rel_path(root, f)} -> references client brief but client-brief/ directory is missing")


def _validate_proposal_doc(result: Result, root: Path, file: Path, text: str, meta: dict[str, str], brief_files: list[Path]) -> None:
    rel = _rel_path(root, file)

    if "change_id" not in meta:
        result.errors.append(f"{rel} -> missing Change ID")
    else:
        cid = meta["change_id"]
        if not re.match(r'^[a-z0-9]+(?:-[a-z0-9]+)*$', cid):
            result.errors.append(f"{rel} -> invalid Change ID format '{cid}', must be kebab-case")

    if "status" not in meta:
        result.errors.append(f"{rel} -> missing Status")
    else:
        status_val = meta["status"].lower()
        if status_val not in {"draft", "proposed", "approved", "rejected", "in review"}:
            result.warnings.append(f"{rel} -> Status '{meta['status']}' is non-standard")

    if "source_brief" not in meta:
        result.errors.append(f"{rel} -> missing Source brief")
    else:
        brief_ref = root / meta["source_brief"]
        if not brief_ref.exists() and not _is_brief_filename(meta["source_brief"], brief_files):
            result.errors.append(f"{rel} -> Source brief '{meta['source_brief']}' does not exist in client-brief/")

    if "affected_modules" not in meta:
        result.errors.append(f"{rel} -> missing Affected modules")
    if "expected_code_paths" not in meta:
        result.errors.append(f"{rel} -> missing Expected code paths")
    else:
        _check_code_paths_exist(result, root, rel, meta["expected_code_paths"], "Expected code paths")


def _validate_task_doc(result: Result, root: Path, file: Path, text: str, meta: dict[str, str], proposal_files: dict[str, Path]) -> None:
    rel = _rel_path(root, file)

    if "change_id" not in meta:
        result.errors.append(f"{rel} -> missing Change ID")
    else:
        cid = meta["change_id"]
        if not re.match(r'^[a-z0-9]+(?:-[a-z0-9]+)*$', cid):
            result.errors.append(f"{rel} -> invalid Change ID format '{cid}', must be kebab-case")

    if "status" not in meta:
        result.errors.append(f"{rel} -> missing Status")

    if "proposal_path" not in meta:
        result.errors.append(f"{rel} -> missing Proposal path")
    else:
        p_path = root / meta["proposal_path"]
        if not p_path.exists():
            result.errors.append(f"{rel} -> Proposal path '{meta['proposal_path']}' does not exist")
        elif "change_id" in meta:
            p_meta = _parse_metadata(p_path.read_text(encoding="utf-8"))
            if p_meta.get("change_id") != meta["change_id"]:
                result.warnings.append(f"{rel} -> Change ID '{meta['change_id']}' does not match proposal Change ID '{p_meta.get('change_id')}'")

    if "stable_path" not in meta:
        result.warnings.append(f"{rel} -> missing Stable path (optional at task stage)")
    else:
        s_path = root / meta["stable_path"]
        if s_path.exists():
            s_meta = _parse_metadata(s_path.read_text(encoding="utf-8"))
            if "change_id" in meta and s_meta.get("change_id") != meta["change_id"]:
                result.warnings.append(f"{rel} -> Change ID '{meta['change_id']}' does not match stable Change ID '{s_meta.get('change_id')}'")

    if "target_code_paths" not in meta:
        result.errors.append(f"{rel} -> missing Target code paths")
    else:
        _check_code_paths_exist(result, root, rel, meta["target_code_paths"], "Target code paths")


def _validate_stable_doc(result: Result, root: Path, file: Path, text: str, meta: dict[str, str],
                         proposal_files: dict[str, Path], task_files: dict[str, Path]) -> None:
    rel = _rel_path(root, file)

    if "change_id" not in meta:
        result.errors.append(f"{rel} -> missing Change ID")
    else:
        cid = meta["change_id"]
        if not re.match(r'^[a-z0-9]+(?:-[a-z0-9]+)*$', cid):
            result.errors.append(f"{rel} -> invalid Change ID format '{cid}', must be kebab-case")

    if "status" not in meta:
        result.errors.append(f"{rel} -> missing Status")
    else:
        if "change_id" in meta and meta["change_id"] in proposal_files:
            pfile = proposal_files[meta["change_id"]]
            p_meta = _parse_metadata(pfile.read_text(encoding="utf-8"))
            p_status = p_meta.get("status", "").lower()
            if p_status in {"draft", "proposed"}:
                result.warnings.append(f"{rel} -> stable Status is '{meta['status']}' but corresponding proposal status is '{p_status}'")

    if "source_brief" not in meta:
        result.errors.append(f"{rel} -> missing Source brief")

    if "proposal_path" not in meta:
        result.errors.append(f"{rel} -> missing Proposal path")
    else:
        p_path = root / meta["proposal_path"]
        if not p_path.exists():
            result.errors.append(f"{rel} -> Proposal path '{meta['proposal_path']}' does not exist")

    if "tasks_path" not in meta:
        result.errors.append(f"{rel} -> missing Tasks path")
    else:
        t_path = root / meta["tasks_path"]
        if not t_path.exists():
            result.errors.append(f"{rel} -> Tasks path '{meta['tasks_path']}' does not exist")

    if "bound_code_paths" not in meta:
        result.errors.append(f"{rel} -> missing Bound code paths")
    else:
        _check_code_paths_exist(result, root, rel, meta["bound_code_paths"], "Bound code paths")


def _is_brief_filename(ref: str, brief_files: list[Path]) -> bool:
    ref_norm = ref.replace("\\", "/").rstrip("/")
    for bf in brief_files:
        if bf.as_posix().endswith(ref_norm) or ref_norm.endswith(bf.name):
            return True
    return False


def _check_code_paths_exist(result: Result, root: Path, rel: str, paths_str: str, label: str) -> None:
    for raw in paths_str.split(","):
        p = raw.strip()
        if not p:
            continue
        target = root / p
        if not target.exists():
            result.warnings.append(f"{rel} -> {label} path '{p}' does not exist under project root")
