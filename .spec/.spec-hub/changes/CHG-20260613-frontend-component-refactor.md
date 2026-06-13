# Change Record: Frontend Component Refactor

* *Change ID*: chg-20260612-frontend-component-refactor
* *Date*: 2026-06-13
* *Author*: AI Agent (opencode)

## Summary
Refactor del WorkspacePageComponent monolito (636 líneas) en 5 componentes standalone reutilizables. Reemplazo del parser Markdown casero por parser GFM completo. Fix de ApiService para usar proxy `/api`. Actualización de HomePageComponent con los 5 templates.

## Platforms Affected
- Frontend (Angular 20 standalone)

## Files Modified
- `frontend/src/app/pages/workspace-page.component.ts` — refactor: 636→280 líneas, orquesta subcomponentes
- `frontend/src/app/pages/home-page.component.ts` — menciona 5 templates
- `frontend/src/app/core/api.service.ts` — API_BASE → /api
- `frontend/src/app/core/models.ts` — tipos compartidos añadidos
- `frontend/src/app/shared/markdown.ts` — eliminado

## Files Created
- `frontend/src/app/shared/markdown-parser.ts` — parser GFM (tablas, links, imágenes, blockquotes, code fence, checklists, bold, italic)
- `frontend/src/app/shared/file-tree.component.ts` — árbol extraído como standalone
- `frontend/src/app/shared/editor-tab.component.ts` — tabs con botón de cierre "×"
- `frontend/src/app/shared/markdown-preview.component.ts` — preview con parser GFM
- `frontend/src/app/shared/command-palette.component.ts` — paleta de comandos extraída
- `frontend/src/app/shared/tracking-panel.component.ts` — tracking panel extraído

## Build Status
- `ng build` — ✅ 0 errors, warnings solo de dependencias third-party (mermaid)

## Acceptance Criteria Met
- [x] WorkspacePageComponent se redujo de 636 a ~280 líneas
- [x] 5 componentes standalone extraídos y funcionales
- [x] Parser Markdown GFM soporta tablas, links, imágenes, blockquotes, code fence, checklists
- [x] ApiService usa proxy `/api` en lugar de URL hardcodeada
- [x] HomePageComponent menciona los 5 templates
- [x] Pestañas se pueden cerrar individualmente con botón "×"
- [x] Build compila sin errores

## Pre-deploy Checklist
- [x] Build: `ng build` exitoso
- [x] Breaking changes: ninguno (misma API de componentes hacia el exterior)
- [x] Regresión: misma funcionalidad preservada

## Sign-offs
- *Code review*: Pendiente
- *QA*: Pendiente
