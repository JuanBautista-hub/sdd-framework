# SDD Framework — AGENTS.md

## ⚠️ FRAMEWORK RULES (MANDATORY FOR ALL AGENTS) con las reglas de lectura obligatoria: .spec/context-summary.md (token-efficient project state), .spec/current-session.md (session handoff), .spec/.spec-hub/business-rules/framework-constitution.md, Client brief, agent-instructions.md (global rules + MANDATORY finalization) y .spec/.spec-hub/business-rules/task-completion-rules.md (automatic task marking).
## Project layout

```
sdd_framework/       # Python backend package
  generator.py       # Core scaffold engine (ProjectConfig, generate_project, build_zip_bytes)
  registry.py        # TemplateProvider ABC, TemplateRegistry, TemplateManifest
  _blank.py          # BlankTemplate — user management module (generic)
  _demo_login.py     # DemoLoginTemplate — auth MVP with hotel/motel specs
  _demo_console.py   # DemoConsoleTemplate — terminal-first console app
  _demo_existing.py  # DemoExistingTemplate — tech-agnostic project inventory
  _demo_jira.py      # DemoJiraTemplate — full e-commerce with 3 epics
  validator.py       # .spec-hub/ traceability validator
  cli.py             # argparse CLI
sdd_web.py           # FastAPI server (main entrypoint for dev)
tests/               # pytest suite
  test_generator.py
  test_validator.py
  test_web_app.py
frontend/            # Angular 20 standalone app
  src/app/
    core/api.service.ts    # fetch()‑based, NOT HttpClient
    pages/                 # 5 routes: /, /create, /guide, /open, /workspace
  proxy.conf.json    # /api → http://127.0.0.1:8000, strips /api prefix
dev.ps1 / dev.cmd    # Windows‑only launcher (starts both servers, opens browser)
```

## Commands

```powershell
# Backend
pip install -r requirements.txt
python sdd_web.py                                          # uvicorn on :8000
python -m pytest                                            # all tests
python -m pytest tests\test_generator.py -k demo_login      # single test
python -m sdd_framework.cli --name P --backend Python --frontend Angular --deployment zip
python -m sdd_framework.cli --name P --backend Python --frontend Angular --deployment local --local-path D:\projects\P --template demo_login

# Frontend
cd frontend
npm install
npm start                   # ng serve --proxy-config proxy.conf.json on :4200
npm test                    # ng test (Karma)

# Full dev (Windows only)
.\dev.ps1                   # or dev.cmd — kills old processes, starts both, waits up to 60s
```

## Architecture notes

- **Generator stack aliases** (use these exact values): `Python (FastAPI)`, `.NET 10`, `.NET 10 (Console)`, `Node.js (TypeScript)`, `React`, `Angular`, `Blazor`, `Vue.js`, `SolidJS`, `Console`.
- **5 template types** (loaded from `registry.py`): `blank`, `demo_login`, `demo_console`, `demo_existing`, `demo_jira`. Each generates different `.spec-hub/` content.
- **API `/generate`** accepts both JSON **and** `application/x-www-form-urlencoded` (frontend sends form data).
- **Workspace auto‑resolution**: `resolve_workspace_root()` finds `SddTemplate.vstemplate` upward; the API doesn't need the exact project subfolder.
- **Health check**: `GET /.well-known/appspecific/com.chrome.devtools.json` — used by dev.ps1 to wait for backend readiness.
- **CORS**: only `localhost:4200` and `127.0.0.1:4200` allowed.

## Conventions

- **Python 3.10+**: uses `Path | None`, `from __future__ import annotations`.
- **Change IDs** must be kebab‑case (regex: `^[a-z0-9]+(?:-[a-z0-9]+)*$`) — enforced by `validator.py`.
- **Spec proposal metadata** must include: `*Change ID*`, `*Status*`, `*Source brief*`, `*Affected modules*`, `*Expected code paths*`.
- **No linter/formatter config at root** (ruff.toml, .editorconfig, .eslintrc only exist inside generated projects).
- **No git repo** — the root directory has no `.git`.
- **No py.typed** marker — the package is not PEP 561 compliant.
- **Client brief files**: read in numeric order; higher number takes priority. Spanish content common.
