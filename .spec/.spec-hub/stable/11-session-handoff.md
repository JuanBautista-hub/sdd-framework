# Stable Spec: Session Handoff

* *Change ID*: chg-20260613-session-handoff
* *Status*: approved
* *Source brief*: client-brief/01_original_scope.md
* *Proposal path*: .spec-hub/proposals/11-session-handoff.md
* *Tasks path*: .spec-hub/tasks/11-session-handoff.md
* *Bound code paths*: ../.spec/current-session.md, ../.spec/copilot-instructions.md, ../AGENTS.md, ../sdd_framework/generator.py

## Purpose
Garantizar que un agente AI que inicia un nuevo chat pueda retomar el trabajo exactamente donde quedó, sin pérdida de contexto.

## Scope
### Included
* .spec/current-session.md con estado: Change ID, step, last action, last commit, next action, decisions
* Lectura obligatoria al inicio de cada chat (copilot-instructions.md)
* Referencia en AGENTS.md
* Template generado en todos los workspaces nuevos

### Excluded
* Auto-generación desde git
* UI web
* Sesiones múltiples

## Business Rules
* SESSION-01: Cada agente debe leer current-session.md al iniciar un chat
* SESSION-02: Al finalizar una sesión, actualizar current-session.md con el nuevo estado
* SESSION-03: Si no hay sesión activa, current-session.md indica "no active session"

## Validation Criteria
* copilot-instructions.md incluye current-session.md en la lista de lectura obligatoria
* AGENTS.md referencia el archivo
* Tests pasan
