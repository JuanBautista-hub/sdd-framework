# Tasks: Frontend Component Refactor

* *Change ID*: chg-20260612-frontend-component-refactor
* *Status*: implementation-completed
* *Proposal path*: .spec-hub/proposals/06-frontend-component-refactor.md
* *Target code paths*: ../frontend/src/app/shared/, ../frontend/src/app/pages/

## Analysis
* [ ] Identificar límites del monolito WorkspacePage (636 líneas)
* [ ] Definir API de cada componente extraído (inputs, outputs, state)
* [ ] Planificar parser Markdown GFM completo

## Implementation
* [ ] MarkdownParser — clase standalone con parser GFM (tablas, links, imágenes, blockquotes, code fence, checklists, Mermaid)
* [ ] FileTreeComponent — árbol expandible con iconos, selección, colapso lateral
* [ ] EditorTabComponent — tab individual con nombre, ruta y botón de cierre "×"
* [ ] MarkdownPreviewComponent — preview con parser GFM completo
* [ ] CommandPaletteComponent — paleta con selector + botones rápidos (9 comandos SDD)
* [ ] TrackingPanelComponent — 5 preguntas con ciclo pending/in-progress/done
* [ ] Refactor WorkspacePageComponent — reducir de ~636 a ~100 líneas (orquestación de subcomponentes)
* [ ] Fix ApiService — cambiar API_BASE de http://127.0.0.1:8000 a /api
* [ ] Actualizar HomePageComponent — mencionar los 5 templates (blank, demo_login, demo_console, demo_existing, demo_jira)

## Validation
* [ ] WorkspacePage carga y muestra árbol, pestañas, editor, preview, paleta y tracking
* [ ] Pestañas se abren y cierran individualmente
* [ ] MarkdownPreview renderiza tablas, links, imágenes, blockquotes, code fence, checklists
* [ ] ApiService funciona con el proxy /api -> localhost:8000
* [ ] npm start sin errores de compilación
* [ ] npm test pasa

## Deliverable
* Componentes standalone extraídos y funcionales
* Parser Markdown GFM reemplaza al parser casero
* WorkspacePageComponent refactorizado como orquestador
