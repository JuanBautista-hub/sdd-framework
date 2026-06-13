# Tasks: Frontend Workspace

* *Change ID*: chg-20260612-frontend-workspace
* *Status*: approved
* *Proposal path*: .spec-hub/proposals/04-frontend-workspace.md
* *Target code paths*: ../frontend/src/app/

## Analysis
* [x] Definir rutas y componentes principales
* [x] Diseñar experiencia de workspace (árbol + pestañas + editor + preview)
* [x] Seleccionar stack: Angular 20 standalone + Tailwind CSS

## Implementation
* [x] HomePageComponent con dashboard de 4 cards
* [x] CreatePageComponent con formulario de generación
* [x] GuidePageComponent con documentación completa
* [x] OpenPageComponent para abrir workspace por ruta
* [x] WorkspacePageComponent con:
  - [x] Árbol de archivos expandible
  - [x] Pestañas de archivos abiertos
  - [x] Editor Markdown con auto-save (700ms)
  - [x] Vista previa Markdown en vivo
  - [x] Paleta de comandos SDD (9 comandos)
  - [x] Panel de seguimiento (5 preguntas)
* [x] ApiService con llamadas REST al backend
* [x] Persistencia en localStorage (pestañas, scroll, estado)
* [x] Tema claro/oscuro con Tailwind CSS
* [x] Proxy config para /api -> localhost:8000

## Validation
* [x] Test: navegación entre todas las rutas funciona
* [x] Test: generación de proyecto desde UI
* [x] Test: editor guarda y recupera contenido
* [x] Test: vista previa renderiza Markdown correctamente

## Deliverable
* Frontend Angular funcional con todos los componentes