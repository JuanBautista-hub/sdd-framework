from __future__ import annotations

import io
from pathlib import Path

from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, StreamingResponse
import uvicorn

from sdd_framework.generator import (
    ProjectConfig,
    build_zip_bytes,
    generate_project,
    list_generated_files,
    list_workspace_files,
    read_workspace_file,
    resolve_workspace_root,
    write_workspace_file,
)
from sdd_framework.registry import TemplateRegistry
from sdd_framework.validator import validate_spec_traceability
app = FastAPI(title="SDD Framework API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200", "http://127.0.0.1:4200"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/.well-known/appspecific/com.chrome.devtools.json")
def chrome_devtools_probe() -> JSONResponse:
    return JSONResponse({"status": "ok"})


@app.get("/templates")
def list_templates() -> JSONResponse:
    return JSONResponse([
        {"type": m.type, "label": m.label, "description": m.description}
        for m in TemplateRegistry.all()
    ])


@app.get("/workspace-file")
def workspace_file(root: str, path: str) -> JSONResponse:
    try:
        workspace_root = Path(root)
        resolved_root = resolve_workspace_root(workspace_root) or workspace_root
        return JSONResponse({"path": path, "content": read_workspace_file(resolved_root, path)})
    except Exception as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@app.get("/workspace-files")
def workspace_files(root: str) -> JSONResponse:
    try:
        workspace_root = Path(root)
        resolved_root = resolve_workspace_root(workspace_root) or workspace_root
        return JSONResponse({"root": str(resolved_root), "files": list_workspace_files(resolved_root)})
    except Exception:
        return JSONResponse({"root": root, "files": []})


@app.put("/workspace-file")
async def update_workspace_file(request: Request) -> JSONResponse:
    payload = await request.json()
    try:
        workspace_root = Path(payload["root"])
        resolved_root = resolve_workspace_root(workspace_root) or workspace_root
        path = payload["path"]
        content = payload.get("content", "")
        write_workspace_file(resolved_root, path, content)
        return JSONResponse({"status": "ok", "path": path})
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.post("/generate", response_model=None)
async def generate(request: Request):
    content_type = request.headers.get("content-type", "")
    if "application/json" in content_type:
        payload = await request.json()
    else:
        form = await request.form()
        payload = dict(form)

    try:
        config = ProjectConfig(
            project_name=payload["project_name"],
            backend_stack=payload["backend_stack"],
            frontend_stack=payload["frontend_stack"],
            deployment_method=payload["deployment_method"],
            template_type=payload.get("template_type", "blank"),
            output_dir=Path(payload.get("output_dir", ".")),
            local_path=Path(payload["local_path"]) if payload.get("local_path") else None,
            discovery={
                "who_uses": payload.get("who_uses", ""),
                "problem_solves": payload.get("problem_solves", ""),
                "main_flow": payload.get("main_flow", ""),
                "data_stored": payload.get("data_stored", ""),
                "first_delivery": payload.get("first_delivery", ""),
            },
        )
    except KeyError as exc:
        raise HTTPException(status_code=422, detail=f"Missing field: {exc.args[0]}") from exc

    if config.deployment_method == "zip":
        data = build_zip_bytes(config)
        files = list_generated_files(config)
        headers = {
            "Content-Disposition": f'attachment; filename="{config.project_name}.zip"',
            "X-Generated-Count": str(len(files)),
            "X-Generated-Files": ", ".join(files[:8]),
        }
        return StreamingResponse(io.BytesIO(data), media_type="application/zip", headers=headers)

    output = generate_project(config)
    files = list_generated_files(config)
    return JSONResponse(
        {
            "status": "ok",
            "output": str(output),
            "file_count": len(files),
            "files": files,
            "discovery": {
                "who_uses": payload.get("who_uses", ""),
                "problem_solves": payload.get("problem_solves", ""),
                "main_flow": payload.get("main_flow", ""),
                "data_stored": payload.get("data_stored", ""),
                "first_delivery": payload.get("first_delivery", ""),
            },
        }
    )


@app.post("/validate")
async def validate(request: Request) -> JSONResponse:
    payload = await request.json()
    root = Path(payload.get("root", ""))
    if not root.is_absolute():
        root = Path.cwd() / root
    result = validate_spec_traceability(root)
    return JSONResponse(
        {
            "status": "PASS" if result.ok() else "FAIL",
            "errors": result.errors,
            "warnings": result.warnings,
            "summary": f"{len(result.errors)} errors, {len(result.warnings)} warnings",
        }
    )


if __name__ == "__main__":
    uvicorn.run("sdd_web:app", host="127.0.0.1", port=8000, reload=False, access_log=False, log_level="warning")
