# Tasks: Web API REST

* *Change ID*: chg-20260612-web-api
* *Status*: approved
* *Proposal path*: .spec-hub/proposals/03-web-api.md
* *Target code paths*: ../sdd_web.py, ../tests/test_web_app.py

## Analysis
* [x] Definir endpoints y contratos REST
* [x] Configurar CORS para desarrollo local
* [x] Diseñar auto-resolve de workspace root

## Implementation
* [x] Crear sdd_web.py con FastAPI
* [x] Endpoint POST /generate (JSON y form-data)
* [x] Endpoint GET /workspace-files
* [x] Endpoint GET /workspace-file
* [x] Endpoint PUT /workspace-file
* [x] Endpoint POST /validate
* [x] CORS para localhost:4200 y 127.0.0.1:4200
* [x] Auto-resolve workspace root

## Validation
* [x] Test: ZIP generation retorna content-type correcto
* [x] Test: local generation escribe archivos en disco
* [x] Test: workspace file read/write roundtrip
* [x] Test: auto-resolve encuentra SddTemplate.vstemplate
* [x] Test: 4 templates funcionan via API

## Deliverable
* Web API funcional con tests de integración