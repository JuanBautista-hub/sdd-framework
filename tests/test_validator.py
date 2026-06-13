from __future__ import annotations

from pathlib import Path

from sdd_framework.validator import validate_spec_traceability


def test_validator_missing_dir(tmp_path: Path) -> None:
    root = tmp_path / "nonexistent"
    result = validate_spec_traceability(root)
    assert not result.ok()
    assert any("does not exist" in e for e in result.errors)


def test_validator_missing_spec_hub(tmp_path: Path) -> None:
    root = tmp_path
    result = validate_spec_traceability(root)
    assert not result.ok()
    assert any(".spec-hub" in e for e in result.errors)


def test_validator_empty_spec_hub(tmp_path: Path) -> None:
    root = tmp_path
    (root / ".spec-hub" / "proposals").mkdir(parents=True)
    (root / ".spec-hub" / "tasks").mkdir(parents=True)
    (root / ".spec-hub" / "stable").mkdir(parents=True)
    result = validate_spec_traceability(root)
    assert result.ok()


def test_validator_proposal_missing_change_id(tmp_path: Path) -> None:
    root = tmp_path
    spec = root / ".spec-hub"
    (spec / "proposals").mkdir(parents=True)
    (spec / "tasks").mkdir(parents=True)
    (spec / "stable").mkdir(parents=True)
    (spec / "proposals" / "my-change.md").write_text(
        "# My Change\n\nSome content without metadata\n", encoding="utf-8"
    )
    result = validate_spec_traceability(root)
    assert not result.ok()
    assert any("missing Change ID" in e for e in result.errors)


def test_validator_proposal_invalid_change_id(tmp_path: Path) -> None:
    root = tmp_path
    spec = root / ".spec-hub"
    (spec / "proposals").mkdir(parents=True)
    (spec / "tasks").mkdir(parents=True)
    (spec / "stable").mkdir(parents=True)
    (spec / "proposals" / "my-change.md").write_text(
        "* *Change ID*: Invalid_ID_With_Underscores\n"
        "* *Status*: draft\n"
        "* *Source brief*: client-brief/01_scope.md\n"
        "* *Affected modules*: payments\n"
        "* *Expected code paths*: src/\n",
        encoding="utf-8",
    )
    result = validate_spec_traceability(root)
    assert not result.ok()
    assert any("missing Change ID" in e for e in result.errors) or any("invalid Change ID" in e for e in result.errors)


def test_validator_proposal_missing_required_fields(tmp_path: Path) -> None:
    root = tmp_path
    spec = root / ".spec-hub"
    (spec / "proposals").mkdir(parents=True)
    (spec / "tasks").mkdir(parents=True)
    (spec / "stable").mkdir(parents=True)
    (spec / "proposals" / "add-payment.md").write_text(
        "* *Change ID*: add-payment-support\n"
        "* *Status*: draft\n",
        encoding="utf-8",
    )
    result = validate_spec_traceability(root)
    assert any("missing Source brief" in e for e in result.errors)
    assert any("missing Affected modules" in e for e in result.errors)
    assert any("missing Expected code paths" in e for e in result.errors)


def test_validator_task_missing_proposal_path(tmp_path: Path) -> None:
    root = tmp_path
    spec = root / ".spec-hub"
    (spec / "proposals").mkdir(parents=True)
    (spec / "tasks").mkdir(parents=True)
    (spec / "stable").mkdir(parents=True)
    (spec / "tasks" / "add-payment.md").write_text(
        "* *Change ID*: add-payment-support\n"
        "* *Status*: active\n"
        "* *Target code paths*: src/modules/payments/\n",
        encoding="utf-8",
    )
    result = validate_spec_traceability(root)
    assert any("missing Proposal path" in e for e in result.errors)


def test_validator_task_proposal_not_exists(tmp_path: Path) -> None:
    root = tmp_path
    spec = root / ".spec-hub"
    (spec / "proposals").mkdir(parents=True)
    (spec / "tasks").mkdir(parents=True)
    (spec / "stable").mkdir(parents=True)
    (spec / "tasks" / "add-payment.md").write_text(
        "* *Change ID*: add-payment-support\n"
        "* *Status*: active\n"
        "* *Proposal path*: .spec-hub/proposals/add-payment.md\n"
        "* *Target code paths*: src/\n",
        encoding="utf-8",
    )
    result = validate_spec_traceability(root)
    assert any("does not exist" in e for e in result.errors)


def test_validator_task_orpha_n_no_proposal(tmp_path: Path) -> None:
    root = tmp_path
    spec = root / ".spec-hub"
    (spec / "tasks").mkdir(parents=True)
    (spec / "stable").mkdir(parents=True)
    (spec / "tasks" / "orphan-task.md").write_text(
        "* *Change ID*: orphan-change\n"
        "* *Status*: active\n"
        "* *Proposal path*: .spec-hub/proposals/orphan-change.md\n"
        "* *Target code paths*: src/\n",
        encoding="utf-8",
    )
    result = validate_spec_traceability(root)
    assert any("no matching proposal" in e for e in result.errors)


def test_validator_stable_without_proposal_and_tasks(tmp_path: Path) -> None:
    root = tmp_path
    spec = root / ".spec-hub"
    (spec / "stable").mkdir(parents=True)
    (spec / "stable" / "rogue-change.md").write_text(
        "* *Change ID*: rogue-change\n"
        "* *Status*: approved\n"
        "* *Source brief*: client-brief/01_original.md\n"
        "* *Proposal path*: .spec-hub/proposals/rogue-change.md\n"
        "* *Tasks path*: .spec-hub/tasks/rogue-change.md\n"
        "* *Bound code paths*: src/\n",
        encoding="utf-8",
    )
    result = validate_spec_traceability(root)
    assert any("no proposal" in e.lower() for e in result.errors)
    assert any("no tasks" in e.lower() for e in result.errors)


def test_validator_full_valid_traceability(tmp_path: Path) -> None:
    root = tmp_path
    spec = root / ".spec-hub"
    (spec / "client-brief").mkdir(parents=True)
    (spec / "proposals").mkdir(parents=True)
    (spec / "tasks").mkdir(parents=True)
    (spec / "stable").mkdir(parents=True)

    (root / "src").mkdir()
    (spec / "client-brief" / "01_original_scope.md").write_text("# Original Scope\n\nBrief content\n", encoding="utf-8")

    (spec / "proposals" / "add-payment.md").write_text(
        "* *Change ID*: add-payment-support\n"
        "* *Status*: approved\n"
        "* *Source brief*: .spec-hub/client-brief/01_original_scope.md\n"
        "* *Affected modules*: payments\n"
        "* *Expected code paths*: src/modules/payments/\n",
        encoding="utf-8",
    )

    (root / "src" / "modules" / "payments").mkdir(parents=True)

    (spec / "tasks" / "add-payment.md").write_text(
        "* *Change ID*: add-payment-support\n"
        "* *Status*: active\n"
        "* *Proposal path*: .spec-hub/proposals/add-payment.md\n"
        "* *Stable path*: .spec-hub/stable/add-payment.md\n"
        "* *Target code paths*: src/modules/payments/\n",
        encoding="utf-8",
    )

    (spec / "stable" / "add-payment.md").write_text(
        "* *Change ID*: add-payment-support\n"
        "* *Status*: approved\n"
        "* *Source brief*: .spec-hub/client-brief/01_original_scope.md\n"
        "* *Proposal path*: .spec-hub/proposals/add-payment.md\n"
        "* *Tasks path*: .spec-hub/tasks/add-payment.md\n"
        "* *Bound code paths*: src/modules/payments/\n",
        encoding="utf-8",
    )

    result = validate_spec_traceability(root)
    assert result.ok(), f"Expected PASS but got errors: {result.errors}, warnings: {result.warnings}"
