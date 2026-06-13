# Stable Spec: Web API REST

* *Change ID*: chg-20260612-web-api
* *Status*: approved
* *Source brief*: client-brief/01_original_scope.md
* *Proposal path*: .spec-hub/proposals/03-web-api.md
* *Tasks path*: .spec-hub/tasks/03-web-api.md
* *Bound code paths*: ../sdd_web.py

## Purpose
Exponer funcionalidad del framework SDD via API REST para la UI web y consumidores externos.

## Scope
### Included
* 5 endpoints REST
* CORS para localhost:4200 y 127.0.0.1:4200
* Auto-resolve workspace root
* Soporte JSON y form-data en /generate

### Excluded
* Autenticación (ejecución local)
* Rate limiting
* HTTPS (solo HTTP local)

## Endpoints
* POST /generate — genera proyecto (ZIP o local)
* GET /workspace-files?root= — lista archivos
* GET /workspace-file?root=&path= — lee archivo
* PUT /workspace-file — escribe/actualiza archivo
* POST /validate — valida trazabilidad

## Validation Criteria
* /generate produce ZIP descargable o archivos locales
* /workspace-file roundtrip preserva contenido
* /validate retorna errors/warnings según corresponda
* CORS permite peticiones desde los orígenes configurados