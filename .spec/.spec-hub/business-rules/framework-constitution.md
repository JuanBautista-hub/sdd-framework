# Framework Constitution

## Purpose
This document is the execution contract for every AI agent that works inside this framework.

## Global Read Rule
1. Read `architecture/framework-architecture.md` first.
2. Read this constitution next.
3. Read `business-rules/framework-commands.md` after that.
4. On every new chat or fresh task, re-read the global architecture and these rules before touching code.

## Mandatory Read Order
1. Read `client-brief/` in numeric order.
2. Read `business-rules/` and `product/`.
3. Read `proposals/`, `tasks/`, and `stable/`.
4. Only then inspect or modify implementation files.

## Hard Rules
- Do not invent requirements.
- Do not create a new module without a proposal and tasks.
- Do not implement a change that is not traceable to scope or approval.
- Prefer generators, standard framework conventions, and proven design patterns before writing bespoke scaffolding.
- Do not bypass the client brief to satisfy a guess.
- Do not rewrite stable specs casually. Update them only after the proposal is accepted.

## New Module Checklist
1. Define the module vision.
2. Define module business rules.
3. Define user flows.
4. Create or update a proposal.
5. Break the work into tasks.
6. Update stable spec only after approval.
7. Implement the module.
8. Verify and suggest a commit.

## Change Checklist
1. State the requested change.
2. Confirm where it appears in the source of truth.
3. If missing, ask one short clarifying question and stop.
4. Route the change through proposal -> tasks -> stable.
5. Implement only after the previous step exists.
6. Verify results and suggest commit if the work is complete.

## Completion Checklist (MANDATORY)
Cuando termines una feature/módulo y la commitees a master, debes completar obligatoriamente estos 3 pasos (mismo commit o siguiente):

### 1. Actualizar status en tasks
`.spec/.spec-hub/tasks/[feature-name].md`
- `ready-for-implementation` → `implementation-completed`
- Incluir: commit SHA, fecha, plataformas, build status

### 2. Crear change record formal
`.spec/.spec-hub/changes/CHG-[YYYYMMDD]-[FEATURE].md`
Debe contener:
- Resumen del cambio
- Plataformas afectadas
- Archivos modificados
- Compilación / build status
- Criterios de aceptación cumplidos y evidencia
- Checklist pre-deploy
- Sign-offs

### 3. Firmar checklist de seguridad (si aplica)
`.spec/.spec-hub/tasks/SECURITY-VALIDATION-CHECKLIST.md`
- Sign-Off Date
- Sign-Off Tester
- Estado de implementación
- Timeline de QA

> Si no se cumple: se detecta desincronización y puede bloquear despliegue.

## Stop Conditions
- The request conflicts with earlier brief entries.
- The request is outside the approved scope.
- The request skips proposal/tasks/stable.
- The request lacks enough information to implement safely.
