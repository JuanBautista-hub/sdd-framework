# Proposal: Nav Menu Refactor — componente standalone, diseño limpio

* *Change ID*: chg-20260612-nav-menu-refactor
* *Status*: approved
* *Source brief*: client-brief/01_original_scope.md
* *Affected modules*: frontend (04-frontend-workspace)
* *Expected code paths*: ../frontend/src/app/shared/nav-menu.component.ts, ../frontend/src/app/app.component.ts

## Problem
El `<nav>` está inline en `app.component.ts` con un diseño de botones pill pesados visualmente. No es reutilizable, no tiene highlight de ruta activa, y mezcla estructura con estilo.

## Proposed Change
Extraer un `NavMenuComponent` standalone en `shared/` con:
- Diseño horizontal limpio (enlaces sin fondo pill, solo texto + underline/color en hover/active)
- Highlight automático de la ruta activa vía `Router.isActive`
- Botón dark/light mode integrado como input/output para mantenerlo reutilizable
- Mismos items: Home, Create project, Open project, Workspace, Guide

## Implementation
- `shared/nav-menu.component.ts` — standalone, inputs para theme/toggle, routerLink activo
- `app.component.ts` — reemplazar `<nav>` inline por `<sdd-nav-menu>`, pasar theme y toggle

## Expected Impact
- Código más limpio y mantenible
- Nav reutilizable en otras vistas si hace falta
- UX más limpia sin botones pill en la navegación principal

## Out of Scope
- Sidebar o menú vertical
- Nuevos items de navegación
- Dropdowns o submenús
- Responsive hamburguesa
