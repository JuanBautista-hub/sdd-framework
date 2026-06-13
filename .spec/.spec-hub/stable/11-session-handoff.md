# Stable Spec: Session Handoff

* *Change ID*: chg-20260613-session-handoff
* *Status*: approved
* *Source brief*: client-brief/01_original_scope.md
* *Proposal path*: .spec-hub/proposals/11-session-handoff.md
* *Tasks path*: .spec-hub/tasks/11-session-handoff.md
* *Bound code paths*: ../.spec/current-session.md, ../.spec/agent-instructions.md, ../AGENTS.md, ../sdd_framework/generator.py

## Purpose
Garantizar que un agente AI que inicia un nuevo chat pueda retomar el trabajo exactamente donde quedó, sin pérdida de contexto.

## Scope
### Included
* .spec/current-session.md con estado: Change ID, step, last action, last commit, next action, decisions
* Lectura obligatoria al inicio de cada chat (agent-instructions.md)

* agent-instructions.md incluye current-session.md en la lista de lectura obligatoria
* AGENTS.md referencia el archivo
* Tests pasan
