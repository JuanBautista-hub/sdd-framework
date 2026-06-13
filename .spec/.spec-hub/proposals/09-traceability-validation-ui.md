# Proposal: Traceability Validation UI

* *Change ID*: chg-20260613-traceability-validation-ui
* *Status*: approved
* *Source brief*: client-brief/01_original_scope.md, client-brief/02_meeting_minutes.md
* *Affected modules*: frontend (04-frontend-workspace)
* *Expected code paths*: ../frontend/src/app/shared/validation-panel.component.ts, ../frontend/src/app/pages/workspace-page.component.ts, ../frontend/src/app/core/api.service.ts, ../frontend/src/app/core/models.ts

## Problem
El backend tiene un endpoint `POST /validate` que ejecuta el validador de trazabilidad, y el workspace tiene un comando `/verify` en la paleta de comandos, pero solo muestra un mensaje de texto. No hay integración real: el usuario no puede ver errores/warnings de trazabilidad desde la UI.

## Proposed Change
1. Agregar `validate()` al `ApiService` que llame `POST /validate`
2. Crear `ValidationPanelComponent` standalone que muestre:
   - Status: PASS/FAIL con badge visual
   - Lista de errores (rojos) y warnings (amarillos)
   - Summary: "N errors, M warnings"
3. Integrar en `WorkspacePageComponent`:
   - El comando `/verify` ejecuta validación real y muestra resultados
   - Botón "Validate" junto a "Save" para acción rápida

## Implementation
- `models.ts`: agregar `ValidationResult` type
- `api.service.ts`: agregar método `validate(root)`
- `shared/validation-panel.component.ts`: panel standalone con status badge + listas
- `workspace-page.component.ts`: estado `validationResult`, comando `/verify` real, botón Validate

## Expected Impact
- Flujo de validación visual completo (brief → proposal → tasks → stable → verify)
- El vertical slice ahora incluye validación real desde la UI
- Comando `/verify` útil en lugar de decorativo

## Out of Scope
- Auto-validate on save
- Inline annotations en el editor
- Fix sugeridos desde la UI
