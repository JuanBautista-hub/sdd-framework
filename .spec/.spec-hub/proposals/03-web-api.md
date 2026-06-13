# Proposal: Web API REST Module

* *Change ID*: chg-20260612-web-api
* *Status*: approved
* *Source brief*: client-brief/01_original_scope.md
* *Affected modules*: web-api
* *Expected code paths*: ../sdd_web.py, ../tests/test_web_app.py

## Problem
La UI web y consumidores externos necesitan una interfaz programática para generar proyectos y gestionar workspaces.

## Proposed Change
Crear una API REST con FastAPI que exponga endpoints para generar proyectos, leer/escribir archivos del workspace y validar trazabilidad.

## Implementation
* FastAPI app con CORS para localhost:4200
* Endpoints: POST /generate, GET /workspace-files, GET /workspace-file, PUT /workspace-file, POST /validate
* Soporte JSON y form-data en /generate
* Auto-resolve workspace root buscando SddTemplate.vstemplate

## Expected Impact
* Interacción programática con el framework
* Separación clara frontend/backend
* Base para integraciones CI/CD futuras

## Out of Scope
* Autenticación y autorización (ejecución local)
* Rate limiting