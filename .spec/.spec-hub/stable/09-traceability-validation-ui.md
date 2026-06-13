# Stable Spec: Traceability Validation UI

* *Change ID*: chg-20260613-traceability-validation-ui
* *Status*: approved
* *Source brief*: client-brief/01_original_scope.md, client-brief/02_meeting_minutes.md
* *Proposal path*: .spec-hub/proposals/09-traceability-validation-ui.md
* *Tasks path*: .spec-hub/tasks/09-traceability-validation-ui.md
* *Bound code paths*: ../frontend/src/app/shared/validation-panel.component.ts, ../frontend/src/app/pages/workspace-page.component.ts, ../frontend/src/app/core/api.service.ts, ../frontend/src/app/core/models.ts

## Purpose
Integrar el validador de trazabilidad (`POST /validate`) en la UI del workspace para que el comando `/verify` ejecute validación real y muestre resultados visuales.

## Scope
### Included
* `ValidationResult` type en models.ts
* Método `validate(root)` en ApiService
* `ValidationPanelComponent` standalone con badge PASS/FAIL, lista de errores y warnings
* Integración en WorkspacePageComponent: comando `/verify` real, botón Validate

### Excluded
* Auto-validate on save
* Inline annotations en el editor
* Fix sugeridos desde la UI

## Business Rules
* VAL-UI-01: `/verify` debe llamar al endpoint real, no mostrar texto fijo
* VAL-UI-02: Errores se muestran en rojo, warnings en amarillo
* VAL-UI-03: Badge PASS verde / FAIL rojo visible

## API
* `ApiService.validate(root)` → `ValidationResult`

## Validation Criteria
* `/verify` ejecuta validación real y muestra resultados
* Botón Validate funciona
* PASS y FAIL se muestran con badges diferenciados
* Compilación sin errores
