from __future__ import annotations

import io
import zipfile
from pathlib import Path

from sdd_framework.generator import ProjectConfig, build_zip_bytes, generate_project


def test_generate_project_creates_structure(tmp_path: Path) -> None:
    config = ProjectConfig(
        project_name="Demo.Project",
        backend_stack="Python",
        frontend_stack="Angular",
        deployment_method="local",
        output_dir=tmp_path,
        local_path=tmp_path / "install",
        discovery={
            "who_uses": "Engineers",
            "problem_solves": "Standardize generation",
            "main_flow": "Answer questions then generate",
            "data_stored": "Project metadata",
            "first_delivery": "Versioned scaffold",
        },
    )

    output = generate_project(config)

    assert output == tmp_path / "install" / "Demo.Project"
    assert (output / "SddTemplate.vstemplate").exists()
    assert (output / ".spec-hub" / "specs").exists()
    assert (output / ".spec-hub" / "proposals").exists()
    assert (output / ".spec-hub" / "tasks").exists()
    assert (output / ".spec-hub" / "changes").exists()
    assert (output / ".spec-hub" / "stable").exists()
    assert (output / ".spec-hub" / "business-rules" / "framework-constitution.md").exists()
    assert (output / ".spec-hub" / "business-rules" / "framework-commands.md").exists()
    assert (output / ".spec-hub" / "architecture" / "framework-architecture.md").exists()
    assert (output / ".ai-core" / "agents").exists()
    assert (output / ".ai-core" / "agents" / "pm-agent.md").exists()
    assert (output / ".ai-core" / "agents" / "backend-coder.md").exists()
    assert (output / ".ai-core" / "agents" / "frontend-coder.md").exists()
    assert (output / ".ai-core" / "subagents").exists()
    assert (output / ".ai-core" / "skills").exists()
    assert (output / ".ai-core" / "backend-coder.md").exists()
    assert (output / ".ai-core" / "frontend-tools.json").exists()
    assert "Repository" in (output / ".ai-core" / "backend-coder.md").read_text(encoding="utf-8")
    assert "Composition" in (output / ".ai-core" / "frontend-coder.md").read_text(encoding="utf-8")
    assert (output / ".spec-hub" / "client-brief" / "01_original_scope.md").exists()
    assert (output / ".spec-hub" / "client-brief" / "02_meeting_minutes.md").exists()
    assert "Client Brief Original" in (output / ".spec-hub" / "client-brief" / "01_original_scope.md").read_text(encoding="utf-8")
    assert "Historial de Cliente" in (output / ".spec-hub" / "client-brief" / "02_meeting_minutes.md").read_text(encoding="utf-8")
    assert "Standardize generation" in (output / ".spec-hub" / "product" / "vision-scope.md").read_text(encoding="utf-8")
    assert (output / ".spec-hub" / "business-rules" / "global-policies.md").exists()
    assert (output / ".spec-hub" / "product" / "modules" / "01_user_management" / "product-vision.md").exists()
    assert (output / ".spec-hub" / "product" / "modules" / "01_user_management" / "business-rules.md").exists()
    assert (output / ".spec-hub" / "product" / "modules" / "01_user_management" / "user-flows.md").exists()
    assert "Feature Creep" in (output / ".ai-core" / "pm-agent.md").read_text(encoding="utf-8")
    assert "sugiere hacer commit" in (output / ".ai-core" / "pm-agent.md").read_text(encoding="utf-8")
    assert "framework-constitution.md" in (output / ".ai-core" / "pm-agent.md").read_text(encoding="utf-8")
    assert "framework-architecture.md" in (output / ".ai-core" / "pm-agent.md").read_text(encoding="utf-8")
    assert "On every new chat or fresh task" in (output / ".ai-core" / "pm-agent.md").read_text(encoding="utf-8")
    assert "Role: govern scope" in (output / ".ai-core" / "agents" / "pm-agent.md").read_text(encoding="utf-8")
    assert "Role: implement backend changes only" in (output / ".ai-core" / "agents" / "backend-coder.md").read_text(encoding="utf-8")
    assert "Role: implement frontend or console presentation changes only" in (output / ".ai-core" / "agents" / "frontend-coder.md").read_text(encoding="utf-8")
    assert "Hard limits" in (output / ".ai-core" / "agents" / "pm-agent.md").read_text(encoding="utf-8")
    assert "Inputs:" in (output / ".ai-core" / "agents" / "backend-coder.md").read_text(encoding="utf-8")
    assert "Outputs:" in (output / ".ai-core" / "agents" / "frontend-coder.md").read_text(encoding="utf-8")
    assert "Workflow:" in (output / ".ai-core" / "agents" / "pm-agent.md").read_text(encoding="utf-8")
    assert "Definition of done:" in (output / ".ai-core" / "agents" / "backend-coder.md").read_text(encoding="utf-8")
    assert "Definition of done:" in (output / ".ai-core" / "agents" / "frontend-coder.md").read_text(encoding="utf-8")
    assert "Global Read Rule" in (output / ".spec-hub" / "business-rules" / "framework-constitution.md").read_text(encoding="utf-8")
    assert "Do not create a new module without a proposal and tasks" in (output / ".spec-hub" / "business-rules" / "framework-constitution.md").read_text(encoding="utf-8")
    assert "/proposal create" in (output / ".spec-hub" / "business-rules" / "framework-commands.md").read_text(encoding="utf-8")
    assert "Prefer the stack generator first" in (output / ".spec-hub" / "business-rules" / "framework-commands.md").read_text(encoding="utf-8")
    assert "Read `architecture/framework-architecture.md`" in (output / ".spec-hub" / "business-rules" / "framework-commands.md").read_text(encoding="utf-8")
    assert "Framework Architecture" in (output / ".spec-hub" / "architecture" / "framework-architecture.md").read_text(encoding="utf-8")
    assert (output / ".spec-hub" / "product" / "business-rules.md").exists()
    assert (output / ".spec-hub" / "product" / "architecture-minimum.md").exists()
    assert (output / ".spec-hub" / "product" / "vertical-slice.md").exists()
    assert (output / ".spec-hub" / "product" / "roadmap.md").exists()
    assert not (output / ".spec-hub" / "client-brief" / "original-scope.md").exists()
    assert not (output / ".spec-hub" / "product" / "modules" / "core" / "user-flows.md").exists()
    assert not (output / ".spec-hub" / "product" / "modules" / "01-user-management" / "user-flows.md").exists()
    assert not (output / ".spec-hub" / "product" / "modules" / "01-user-management" / "business-rules.md").exists()


def test_build_zip_contains_expected_entries() -> None:
    config = ProjectConfig(
        project_name="Demo.Project",
        backend_stack="Python",
        frontend_stack="React",
        deployment_method="zip",
        output_dir=Path("."),
        discovery={
            "who_uses": "Product team",
            "problem_solves": "Standardize generation",
            "main_flow": "Answer then generate",
            "data_stored": "Specs",
            "first_delivery": "Scaffold",
        },
    )

    data = build_zip_bytes(config)

    with zipfile.ZipFile(io.BytesIO(data), "r") as archive:
        names = set(archive.namelist())

    assert "Demo.Project/SddTemplate.vstemplate" in names
    assert "Demo.Project/.spec-hub/project.md" in names
    assert "Demo.Project/.ai-core/code-analyzer.json" in names
    assert "Demo.Project/.ai-core/agents/" in names


def test_invalid_local_path_rejected(tmp_path: Path) -> None:
    config = ProjectConfig(
        project_name="Demo.Project",
        backend_stack="Python",
        frontend_stack="React",
        deployment_method="local",
        output_dir=tmp_path,
        local_path=Path("relative/path"),
    )

    try:
        generate_project(config)
    except ValueError as exc:
        assert "absolute path" in str(exc)
    else:
        raise AssertionError("Expected ValueError")


def test_demo_login_template_builds_login_spec(tmp_path: Path) -> None:
    config = ProjectConfig(
        project_name="Demo.Project",
        backend_stack=".NET 10",
        frontend_stack="Angular",
        deployment_method="local",
        template_type="demo_login",
        output_dir=tmp_path,
        local_path=tmp_path / "install",
    )

    output = generate_project(config)

    assert "hoteles y moteles" in (output / ".spec-hub" / "client-brief" / "01_original_scope.md").read_text(encoding="utf-8")
    assert "login funcional" in (output / ".spec-hub" / "product" / "vision-scope.md").read_text(encoding="utf-8")
    assert "Bloquear temporalmente la cuenta" in (output / ".spec-hub" / "product" / "business-rules.md").read_text(encoding="utf-8")
    assert "Gestión de Usuarios e Identidades" in (output / ".spec-hub" / "product" / "modules" / "01_user_management" / "product-vision.md").read_text(encoding="utf-8")
    assert "Auth MVP Architecture" in (output / ".spec-hub" / "architecture" / "auth-mvp-architecture.md").read_text(encoding="utf-8")
    assert ".NET 10" in (output / ".spec-hub" / "architecture" / "auth-mvp-architecture.md").read_text(encoding="utf-8")
    assert "EF Core 10" in (output / ".spec-hub" / "architecture" / "auth-mvp-architecture.md").read_text(encoding="utf-8")
    assert "PostgreSQL" in (output / ".spec-hub" / "architecture" / "auth-mvp-architecture.md").read_text(encoding="utf-8")
    assert "Factory" in (output / ".spec-hub" / "architecture" / "design-patterns.md").read_text(encoding="utf-8")
    assert "Auth MVP Specification" in (output / ".spec-hub" / "stable" / "auth-mvp.md").read_text(encoding="utf-8")
    assert "Auth MVP" in (output / ".spec-hub" / "proposals" / "auth-mvp.md").read_text(encoding="utf-8")
    assert "Tasks: Auth MVP" in (output / ".spec-hub" / "tasks" / "auth-mvp.md").read_text(encoding="utf-8")
    assert "Angular" in (output / "SDD-README.md").read_text(encoding="utf-8")
    assert "Tailwind CSS utility classes" in (output / "SDD-README.md").read_text(encoding="utf-8")
    assert "Adapter" in (output / ".ai-core" / "backend-coder.md").read_text(encoding="utf-8")
    assert "Tailwind utility classes" in (output / ".ai-core" / "frontend-coder.md").read_text(encoding="utf-8")
    assert "Prefer the stack generator or scaffold command first" in (output / ".ai-core" / "frontend-coder.md").read_text(encoding="utf-8")
    assert "Workflow:" in (output / ".ai-core" / "backend-coder.md").read_text(encoding="utf-8")
    assert "Done when the change is isolated" in (output / ".ai-core" / "frontend-coder.md").read_text(encoding="utf-8")


def test_demo_login_template_supports_solid(tmp_path: Path) -> None:
    config = ProjectConfig(
        project_name="Demo.Project",
        backend_stack="Python (FastAPI)",
        frontend_stack="SolidJS",
        deployment_method="local",
        template_type="demo_login",
        output_dir=tmp_path,
        local_path=tmp_path / "install",
    )

    output = generate_project(config)

    assert (output / "src" / "App.tsx").exists()
    assert "SolidJS" in (output / ".ai-core" / "frontend-coder.md").read_text(encoding="utf-8")


def test_demo_console_template_builds_console_app(tmp_path: Path) -> None:
    config = ProjectConfig(
        project_name="Demo.Project",
        backend_stack=".NET 10 (Console)",
        frontend_stack="Console",
        deployment_method="local",
        template_type="demo_console",
        output_dir=tmp_path,
        local_path=tmp_path / "install",
    )

    output = generate_project(config)

    assert (output / "Program.cs").exists()
    assert not (output / "src" / "App.tsx").exists()
    assert "terminal-first" in (output / "SDD-README.md").read_text(encoding="utf-8")
    assert ".NET 10 (Console)" in (output / "SDD-README.md").read_text(encoding="utf-8")
    assert "terminal prompts" in (output / ".ai-core" / "frontend-coder.md").read_text(encoding="utf-8")
    assert "dotnet build" in (output / ".ai-core" / "frontend-tools.json").read_text(encoding="utf-8")
    assert (output / ".spec-hub" / "architecture" / "cli-demo-architecture.md").exists()
    assert (output / ".spec-hub" / "product" / "modules" / "01_cli_core" / "user-flows.md").exists()


def test_demo_existing_template_builds_technology_agnostic_inventory(tmp_path: Path) -> None:
    config = ProjectConfig(
        project_name="Demo.Project",
        backend_stack="Node.js (TypeScript)",
        frontend_stack="Vue.js",
        deployment_method="local",
        template_type="demo_existing",
        output_dir=tmp_path,
        local_path=tmp_path / "install",
    )

    output = generate_project(config)

    assert "technology-agnostic" in (output / ".spec-hub" / "stable" / "existing-projects.md").read_text(encoding="utf-8")
    assert "inventario unificado" in (output / ".spec-hub" / "client-brief" / "01_original_scope.md").read_text(encoding="utf-8")
    assert (output / ".spec-hub" / "proposals" / "existing-projects.md").exists()
    assert (output / ".spec-hub" / "tasks" / "existing-projects.md").exists()
    assert (output / ".spec-hub" / "stable" / "existing-projects.md").exists()
    assert (output / ".spec-hub" / "architecture" / "existing-projects-architecture.md").exists()
    assert (output / ".spec-hub" / "product" / "modules" / "01_project_inventory" / "user-flows.md").exists()
    assert "Existing Projects Architecture" in (output / ".spec-hub" / "architecture" / "existing-projects-architecture.md").read_text(encoding="utf-8")
