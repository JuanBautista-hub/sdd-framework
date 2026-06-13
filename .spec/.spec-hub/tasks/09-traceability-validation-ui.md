# Tasks: Traceability Validation UI

* *Change ID*: chg-20260613-traceability-validation-ui
* *Status*: implementation-completed
* *Proposal path*: .spec-hub/proposals/09-traceability-validation-ui.md
* *Target code paths*: ../frontend/src/app/core/models.ts, ../frontend/src/app/core/api.service.ts, ../frontend/src/app/shared/validation-panel.component.ts, ../frontend/src/app/pages/workspace-page.component.ts

## Analysis
* [x] Identificar response del endpoint POST /validate (status, errors, warnings, summary)
* [x] Definir estado de validación en WorkspacePage
* [x] Diseñar panel visual: badge PASS/FAIL, lista errores, lista warnings

## Implementation
* [ ] Agregar ValidationResult type en models.ts
* [ ] Agregar validate(root) en ApiService
* [ ] Crear shared/validation-panel.component.ts
* [ ] Integrar en workspace-page: /verify ejecuta validate(), botón Validate, mostrar panel

## Validation
* [ ] npm start compila sin errores
* [ ] /verify ejecuta validación real y muestra resultados
* [ ] Botón Validate funciona
* [ ] PASS y FAIL se muestran con badges diferenciados

## Deliverable
* ValidationPanelComponent standalone funcional
* /verify command ejecuta validación real
