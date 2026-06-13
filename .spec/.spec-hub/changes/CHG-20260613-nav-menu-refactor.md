# Change Record: Nav Menu Refactor

* *Change ID*: chg-20260612-nav-menu-refactor
* *Date*: 2026-06-13
* *Platforms*: Frontend (Angular)
* *Status*: implemented

## Summary
Extracción del `<nav>` inline de `app.component.ts` a un componente `NavMenuComponent` standalone y reutilizable en `shared/`. Diseño horizontal más limpio (enlaces sin fondo pill, highlight de ruta activa con `routerLinkActive`).

## Files Modified
- `frontend/src/app/shared/nav-menu.component.ts` (created)
- `frontend/src/app/app.component.ts` (refactored)

## Build Status
- `ng build` — success (no errors)
- `tsc --noEmit` — success (no errors)

## Acceptance Criteria
- [x] Los 5 links navegan correctamente
- [x] La ruta activa se marca visualmente (accent color + bottom border)
- [x] Dark/light mode toggle funciona desde el nav
- [x] Diseño limpio sin pill buttons

## Pre-Deploy Checklist
- [x] Compilación exitosa
- [x] No hay regresiones visuales en rutas existentes
- [x] Componente standalone, reutilizable

## Sign-Offs
- Developer: AI Agent
- Date: 2026-06-13
