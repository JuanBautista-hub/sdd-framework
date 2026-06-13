# Proposal: Frontend Component Refactor — Editor Markdown y desacople del WorkspacePage

* *Change ID*: chg-20260612-frontend-component-refactor
* *Status*: approved
* *Source brief*: client-brief/01_original_scope.md, client-brief/02_meeting_minutes.md
* *Affected modules*: frontend (04-frontend-workspace)
* *Expected code paths*: ../frontend/src/app/pages/, ../frontend/src/app/shared/

## Problem
El `WorkspacePageComponent` es un monolito de 636 líneas que combina árbol de archivos, pestañas, editor, preview, paleta de comandos y panel de seguimiento en un solo componente. El parser Markdown es casero y ultra básico: no soporta tablas, enlaces, imágenes, blockquotes, código fence, ni checklists. La experiencia de edición es limitada y el código no es mantenible.

## Proposed Change
1. Extraer componentes reutilizables standalone del WorkspacePage.
2. Reemplazar el parser Markdown casero por una implementación que cubra la sintaxis completa (GFM: tablas, links, imágenes, blockquotes, code fence, checklists).
3. Agregar botón de cierre individual en cada pestaña.
4. Actualizar `api.service.ts` para usar el proxy `/api` en lugar de URL hardcodeada.

## Implementation
* **FileTreeComponent** — árbol expandible con iconos, selección, colapso lateral
* **EditorTabComponent** — tab individual con nombre, ruta, botón de cierre "×"
* **MarkdownPreviewComponent** — preview con parser completo (tablas, links, imágenes, blockquotes, code fence, checklists, Mermaid embebido)
* **CommandPaletteComponent** — paleta de 9 comandos SDD con selector y botones rápidos
* **TrackingPanelComponent** — 5 preguntas con ciclo pending/in-progress/done, persistencia localStorage
* **MarkdownParser** — clase standalone con parser GFM completo (reemplaza `shared/markdown.ts`)
* **ApiService** — cambiar `API_BASE` de `http://127.0.0.1:8000` a `/api` para usar el proxy configurado

## Expected Impact
* WorkspacePageComponent se reduce de ~636 a ~100 líneas (orquestación)
* Editor Markdown profesional con soporte GFM completo
* Componentes reutilizables para futuras features
* ApiService portable entre entornos (dev vía proxy, prod vía mismo origen)

## Out of Scope
* Drag & drop en árbol de archivos
* Snippets / autocompletado
* Multi-cursor en editor
* Colaboración multi-usuario
* Soporte offline completo
