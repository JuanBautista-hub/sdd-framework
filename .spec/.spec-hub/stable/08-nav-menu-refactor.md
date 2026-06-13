# Stable Spec: Nav Menu Refactor

* *Change ID*: chg-20260612-nav-menu-refactor
* *Status*: approved
* *Source brief*: client-brief/01_original_scope.md
* *Proposal path*: .spec-hub/proposals/08-nav-menu-refactor.md
* *Tasks path*: .spec-hub/tasks/08-nav-menu-refactor.md
* *Bound code paths*: ../frontend/src/app/shared/nav-menu.component.ts, ../frontend/src/app/app.component.ts

## Purpose
Extraer el `<nav>` inline de `app.component.ts` a un componente `NavMenuComponent` standalone y reutilizable con diseño horizontal limpio y highlight de ruta activa.

## Scope
### Included
* NavMenuComponent standalone en shared/
* Diseño horizontal limpio (enlaces sin fondo pill)
* Highlight automático de ruta activa via routerLinkActive
* Botón dark/light mode integrado como input/output
* Mismos items: Home, Create project, Open project, Workspace, Guide

### Excluded
* Sidebar o menú vertical
* Nuevos items de navegación
* Dropdowns o submenús
* Responsive hamburguesa

## Business Rules
* NAV-01: La ruta activa se marca con color accent + bottom border
* NAV-02: El nav es reusable via selector `<sdd-nav-menu>`

## Validation Criteria
* Los 5 links navegan correctamente
* Ruta activa se marca visualmente
* Dark/light mode toggle funciona
* Compilación sin errores
