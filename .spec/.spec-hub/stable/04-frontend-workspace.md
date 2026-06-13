# Stable Spec: Frontend Workspace (Angular SPA)

* *Change IDs*: chg-20260612-frontend-workspace, chg-20260612-frontend-component-refactor
* *Status*: approved
* *Source brief*: client-brief/01_original_scope.md
* *Proposal paths*: .spec-hub/proposals/04-frontend-workspace.md, .spec-hub/proposals/06-frontend-component-refactor.md
* *Tasks paths*: .spec-hub/tasks/04-frontend-workspace.md, .spec-hub/tasks/06-frontend-component-refactor.md
* *Bound code paths*: ../frontend/src/app/

## Purpose
Proveer interfaz visual completa para gestionar workspaces SDD.

## Scope
### Included
* 5 rutas: /, /create, /guide, /open, /workspace
* Dashboard con acceso a crear, guía, abrir workspace
* Formulario de generación con selección de template, stacks y deployment
* Guía documental completa del framework
* Editor Markdown con árbol de archivos, pestañas (con botón de cierre) y preview en vivo
* Paleta de comandos SDD (9 comandos)
* Panel de seguimiento (5 preguntas)
* Auto-save a 700ms
* Persistencia en localStorage
* Tema claro/oscuro
* Componentes standalone extraídos: FileTreeComponent, EditorTabComponent, MarkdownPreviewComponent, CommandPaletteComponent, TrackingPanelComponent
* MarkdownParser GFM completo (tablas, links, imágenes, blockquotes, code fence, checklists, Mermaid)
* ApiService usa proxy /api

### Excluded
* Colaboración multi-usuario
* Modo offline completo
* Notificaciones push

## Business Rules
* FE-01: Auto-save a 700ms del último cambio
* FE-02: Estado persistido en localStorage por workspace root
* FE-03: 9 comandos SDD en paleta
* FE-04: 5 preguntas de seguimiento
* FE-05: Pestañas de archivos deben poder cerrarse individualmente con botón "×"
* FE-06: Parser Markdown debe soportar sintaxis GFM completa (tablas, links, imágenes, blockquotes, code fence, checklists)
* FE-07: ApiService debe usar el proxy /api en lugar de URL hardcodeada
* FE-08: Bloques ```mermaid en Markdown deben renderizar diagramas Mermaid en vivo en el preview

## Routes
* / → HomePageComponent
* /create → CreatePageComponent
* /guide → GuidePageComponent
* /open → OpenPageComponent
* /workspace → WorkspacePageComponent

## Validation Criteria
* Editor carga y guarda archivos correctamente
* Preview renderiza Markdown GFM completo (tablas, links, imágenes, blockquotes, code fence, checklists, Mermaid diagrams)
* Paleta de comandos ejecuta acciones sin errores
* Pestañas se abren y cierran individualmente
* ApiService funciona con el proxy /api
* Tema claro/oscuro persiste entre sesiones
* WorkspacePageComponent orquesta subcomponentes sin errores
* npm start compila sin errores
* npm test pasa