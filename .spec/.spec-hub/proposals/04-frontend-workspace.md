# Proposal: Frontend Workspace Module

* *Change ID*: chg-20260612-frontend-workspace
* *Status*: approved
* *Source brief*: client-brief/01_original_scope.md
* *Affected modules*: frontend
* *Expected code paths*: ../frontend/src/app/

## Problem
Los usuarios necesitan una interfaz visual para gestionar workspaces SDD sin usar la terminal.

## Proposed Change
Crear una SPA Angular 20 con dashboard, generador de proyectos, editor Markdown con live preview, paleta de comandos SDD y panel de seguimiento.

## Implementation
* 5 rutas: /, /create, /guide, /open, /workspace
* WorkspacePage con árbol de archivos, pestañas, editor con auto-save (700ms)
* Vista previa Markdown con renderer custom
* Paleta de comandos con 9 comandos SDD
* Persistencia en localStorage
* Tema claro/oscuro con Tailwind CSS

## Expected Impact
* UI completa para el ciclo SDD
* Edición con feedback visual inmediato
* Accesible desde el navegador sin instalación

## Out of Scope
* Colaboración multi-usuario en tiempo real
* Soporte offline completo