# Tasks: Templates API — Endpoint de descubrimiento dinámico

* *Change ID*: chg-20260612-templates-api
* *Status*: implementation-completed
* *Proposal path*: .spec-hub/proposals/07-templates-api.md
* *Target code paths*: ../sdd_web.py, ../tests/test_web_app.py, ../frontend/src/app/core/api.service.ts, ../frontend/src/app/core/models.ts, ../frontend/src/app/pages/create-page.component.ts

## Analysis
* [x] Identificar endpoint necesario y formato de respuesta
* [x] Verificar que TemplateRegistry.all() expone type, label, description

## Implementation
* [x] Añadir GET /templates en sdd_web.py
* [x] Añadir TemplateInfo interface en frontend/models.ts
* [x] Cambiar GenerateRequest.template_type de union type a string
* [x] Añadir getTemplates() en frontend/api.service.ts
* [x] Refactorizar create-page.component.ts: OnInit, *ngFor dinámico, OnTemplateChange con string

## Validation
* [x] Test: GET /templates retorna lista con 5 templates
* [x] Test: cada template tiene type, label, description
* [x] Test: demo_jira está incluido en la respuesta
* [x] Todos los tests existentes siguen pasando

## Deliverable
* Endpoint GET /templates funcional, frontend consume dinámicamente, demo_jira visible en UI, 30+ tests verdes
