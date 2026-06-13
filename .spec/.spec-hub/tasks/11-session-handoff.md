# Tasks: Session Handoff

* *Change ID*: chg-20260613-session-handoff
* *Status*: implementation-completed
* *Proposal path*: .spec-hub/proposals/11-session-handoff.md
* *Target code paths*: ../.spec/current-session.md, ../.spec/copilot-instructions.md, ../AGENTS.md, ../sdd_framework/generator.py

## Analysis
* [x] Definir campos del session state: Change ID, step, last action, last commit, next action, decisions
* [x] Identificar archivos a modificar: copilot-instructions.md, AGENTS.md, generator.py

## Implementation
* [ ] Crear .spec/current-session.md con template de estado
* [ ] Actualizar copilot-instructions.md — agregar session state como lectura obligatoria
* [ ] Actualizar AGENTS.md — mencionar session state
* [ ] Agregar _session_state_text() en generator.py + entry en _base_files()

## Validation
* [ ] python -m pytest pasa
* [ ] Nuevo chat leería current-session.md como primer paso

## Deliverable
* .spec/current-session.md funcional
* copilot-instructions.md y AGENTS.md actualizados
* Generador incluye el template
