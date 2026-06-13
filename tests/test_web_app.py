from __future__ import annotations

from fastapi.testclient import TestClient

from sdd_web import app


client = TestClient(app)


def test_home_page_loads() -> None:
    response = client.get("/", follow_redirects=False)
    assert response.status_code == 404


def test_create_page_loads() -> None:
    response = client.get("/create", follow_redirects=False)
    assert response.status_code == 404


def test_open_page_loads() -> None:
    response = client.get("/open", follow_redirects=False)
    assert response.status_code == 404


def test_workspace_page_loads() -> None:
    response = client.get("/workspace", follow_redirects=False)
    assert response.status_code == 404


def test_list_templates() -> None:
    response = client.get("/templates")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) >= 5
    types = {t["type"] for t in data}
    assert "blank" in types
    assert "demo_login" in types
    assert "demo_console" in types
    assert "demo_existing" in types
    assert "demo_jira" in types
    for t in data:
        assert "type" in t and isinstance(t["type"], str)
        assert "label" in t and isinstance(t["label"], str)
        assert "description" in t and isinstance(t["description"], str)


def test_generate_zip_response() -> None:
    response = client.post(
        "/generate",
        json={
            "project_name": "Demo.Project",
            "backend_stack": "Python (FastAPI)",
            "frontend_stack": "Angular",
            "deployment_method": "zip",
            "output_dir": ".",
        },
    )
    assert response.status_code == 200
    assert response.headers["content-type"].startswith("application/zip")
    assert response.headers["x-generated-count"]
    assert response.headers["x-generated-files"]


def test_generate_local_writes_files(tmp_path) -> None:
    target = tmp_path / "local-install"
    response = client.post(
        "/generate",
        json={
            "project_name": "Demo.Project",
            "backend_stack": "Python (FastAPI)",
            "frontend_stack": "Angular",
            "deployment_method": "local",
            "output_dir": ".",
            "local_path": str(target),
        },
    )
    assert response.status_code == 200
    assert (target / "Demo.Project" / "SddTemplate.vstemplate").exists()
    assert (target / "Demo.Project" / ".spec-hub" / "project.md").exists()
    assert (target / "Demo.Project" / ".ai-core" / "pm-agent.md").exists()
    assert (target / "Demo.Project" / ".spec-hub" / "business-rules" / "framework-constitution.md").exists()
    assert (target / "Demo.Project" / ".spec-hub" / "business-rules" / "framework-commands.md").exists()
    assert (target / "Demo.Project" / ".spec-hub" / "architecture" / "framework-architecture.md").exists()
    assert (target / "Demo.Project" / ".ai-core" / "agents" / "pm-agent.md").exists()
    assert (target / "Demo.Project" / ".ai-core" / "agents" / "backend-coder.md").exists()
    assert (target / "Demo.Project" / ".ai-core" / "agents" / "frontend-coder.md").exists()
    assert "Hard limits" in (target / "Demo.Project" / ".ai-core" / "agents" / "pm-agent.md").read_text(encoding="utf-8")
    assert "Client Brief Original" in (target / "Demo.Project" / ".spec-hub" / "client-brief" / "01_original_scope.md").read_text(encoding="utf-8")
    assert "Define the product vision" in (target / "Demo.Project" / ".spec-hub" / "product" / "vision-scope.md").read_text(encoding="utf-8")
    assert (target / "Demo.Project" / ".spec-hub" / "client-brief" / "original-scope.md").exists() is False
    assert "Repository" in (target / "Demo.Project" / ".ai-core" / "backend-coder.md").read_text(encoding="utf-8")
    assert "Composition" in (target / "Demo.Project" / ".ai-core" / "frontend-coder.md").read_text(encoding="utf-8")
    assert "Prefer the stack generator or scaffold command first" in (target / "Demo.Project" / ".ai-core" / "frontend-coder.md").read_text(encoding="utf-8")
    payload = response.json()
    assert payload["file_count"] > 0
    assert "Demo.Project/SddTemplate.vstemplate" in payload["files"]


def test_workspace_file_roundtrip(tmp_path) -> None:
    target = tmp_path / "local-install"
    create = client.post(
        "/generate",
        json={
            "project_name": "Demo.Project",
            "backend_stack": "Python (FastAPI)",
            "frontend_stack": "Angular",
            "deployment_method": "local",
            "output_dir": ".",
            "local_path": str(target),
        },
    )
    assert create.status_code == 200

    get_response = client.get(
        "/workspace-file",
        params={"root": str(target / "Demo.Project"), "path": ".spec-hub/client-brief/01_original_scope.md"},
    )
    assert get_response.status_code == 200
    assert "Client Brief Original" in get_response.json()["content"]

    put_response = client.put(
        "/workspace-file",
        json={
            "root": str(target / "Demo.Project"),
            "path": ".spec-hub/client-brief/01_original_scope.md",
            "content": "# Edited\n\nChanged from web.",
        },
    )
    assert put_response.status_code == 200
    assert "Changed from web" in (target / "Demo.Project" / ".spec-hub" / "client-brief" / "01_original_scope.md").read_text(encoding="utf-8")


def test_workspace_auto_resolves_project_folder(tmp_path) -> None:
    target = tmp_path / "local-install"
    create = client.post(
        "/generate",
        json={
            "project_name": "Demo.Project",
            "backend_stack": "Python (FastAPI)",
            "frontend_stack": "Angular",
            "deployment_method": "local",
            "output_dir": ".",
            "local_path": str(target),
        },
    )
    assert create.status_code == 200

    parent = str(target)
    response = client.get(
        "/workspace-files",
        params={"root": parent},
    )
    assert response.status_code == 200
    assert "SddTemplate.vstemplate" in response.json()["files"]


def test_generate_demo_login_template(tmp_path) -> None:
    target = tmp_path / "local-install"
    response = client.post(
        "/generate",
        json={
            "project_name": "Demo.Project",
            "backend_stack": ".NET 10",
            "frontend_stack": "Angular",
            "deployment_method": "local",
            "template_type": "demo_login",
            "output_dir": ".",
            "local_path": str(target),
        },
    )
    assert response.status_code == 200
    assert "hoteles y moteles" in (target / "Demo.Project" / ".spec-hub" / "client-brief" / "01_original_scope.md").read_text(encoding="utf-8")
    assert "login funcional" in (target / "Demo.Project" / ".spec-hub" / "product" / "vision-scope.md").read_text(encoding="utf-8")
    assert "Auth MVP Architecture" in (target / "Demo.Project" / ".spec-hub" / "architecture" / "auth-mvp-architecture.md").read_text(encoding="utf-8")
    assert ".NET 10" in (target / "Demo.Project" / ".spec-hub" / "architecture" / "auth-mvp-architecture.md").read_text(encoding="utf-8")
    assert "EF Core 10" in (target / "Demo.Project" / ".spec-hub" / "architecture" / "auth-mvp-architecture.md").read_text(encoding="utf-8")
    assert "Auth MVP Specification" in (target / "Demo.Project" / ".spec-hub" / "stable" / "auth-mvp.md").read_text(encoding="utf-8")
    assert "Angular" in (target / "Demo.Project" / "SDD-README.md").read_text(encoding="utf-8")
    assert "Adapter" in (target / "Demo.Project" / ".ai-core" / "backend-coder.md").read_text(encoding="utf-8")
    assert "Tailwind utility classes" in (target / "Demo.Project" / ".ai-core" / "frontend-coder.md").read_text(encoding="utf-8")


def test_generate_demo_login_template_supports_solid(tmp_path) -> None:
    target = tmp_path / "local-install"
    response = client.post(
        "/generate",
        json={
            "project_name": "Demo.Project",
            "backend_stack": "Python (FastAPI)",
            "frontend_stack": "SolidJS",
            "deployment_method": "local",
            "template_type": "demo_login",
            "output_dir": ".",
            "local_path": str(target),
        },
    )
    assert response.status_code == 200
    assert (target / "Demo.Project" / "src" / "App.tsx").exists()
    assert "SolidJS" in (target / "Demo.Project" / ".ai-core" / "frontend-coder.md").read_text(encoding="utf-8")
    assert (target / "Demo.Project" / ".spec-hub" / "architecture" / "design-patterns.md").exists()
    assert "Tailwind utility classes" in (target / "Demo.Project" / ".ai-core" / "frontend-coder.md").read_text(encoding="utf-8")


def test_generate_demo_console_template(tmp_path) -> None:
    target = tmp_path / "local-install"
    response = client.post(
        "/generate",
        json={
            "project_name": "Demo.Project",
            "backend_stack": ".NET 10 (Console)",
            "frontend_stack": "Console",
            "deployment_method": "local",
            "template_type": "demo_console",
            "output_dir": ".",
            "local_path": str(target),
        },
    )
    assert response.status_code == 200
    assert (target / "Demo.Project" / "Program.cs").exists()
    assert not (target / "Demo.Project" / "src" / "App.tsx").exists()
    assert "terminal-first" in (target / "Demo.Project" / "SDD-README.md").read_text(encoding="utf-8")
    assert "terminal prompts" in (target / "Demo.Project" / ".ai-core" / "frontend-coder.md").read_text(encoding="utf-8")
    assert (target / "Demo.Project" / ".spec-hub" / "architecture" / "cli-demo-architecture.md").exists()
    assert (target / "Demo.Project" / ".spec-hub" / "product" / "modules" / "01_cli_core" / "user-flows.md").exists()
    assert ".NET 10 (Console)" in (target / "Demo.Project" / "SDD-README.md").read_text(encoding="utf-8")


def test_generate_demo_existing_template(tmp_path) -> None:
    target = tmp_path / "local-install"
    response = client.post(
        "/generate",
        json={
            "project_name": "Demo.Project",
            "backend_stack": "Python (FastAPI)",
            "frontend_stack": "Angular",
            "deployment_method": "local",
            "template_type": "demo_existing",
            "output_dir": ".",
            "local_path": str(target),
        },
    )
    assert response.status_code == 200
    assert "inventario" in (target / "Demo.Project" / ".spec-hub" / "client-brief" / "01_original_scope.md").read_text(encoding="utf-8")
    assert "technology-agnostic" in (target / "Demo.Project" / ".spec-hub" / "stable" / "existing-projects.md").read_text(encoding="utf-8")
    assert (target / "Demo.Project" / ".spec-hub" / "architecture" / "existing-projects-architecture.md").exists()
    assert (target / "Demo.Project" / ".spec-hub" / "product" / "modules" / "01_project_inventory" / "user-flows.md").exists()
