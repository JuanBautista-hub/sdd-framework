# Tasks: Nav Menu Refactor

* *Change ID*: chg-20260612-nav-menu-refactor
* *Status*: implementation-completed
* *Proposal path*: .spec-hub/proposals/08-nav-menu-refactor.md
* *Target code paths*: ../frontend/src/app/shared/nav-menu.component.ts, ../frontend/src/app/app.component.ts

## Analysis
* [x] Identificar nav inline en app.component.ts (líneas 15-21)
* [x] Definir API del NavMenuComponent: inputs (theme), outputs (toggleTheme), routerLink activo
* [x] Diseñar estilo limpio horizontal (sin pill buttons)

## Implementation
* [ ] Crear shared/nav-menu.component.ts — standalone con routerLink, active highlight, theme toggle
* [ ] Refactor app.component.ts — reemplazar <nav> por <sdd-nav-menu>

## Validation
* [ ] npm start compila sin errores
* [ ] Los 5 links navegan correctamente
* [ ] La ruta activa se marca visualmente
* [ ] Dark/light mode toggle funciona desde el nav

## Deliverable
* NavMenuComponent standalone funcional
* app.component.ts sin nav inline
