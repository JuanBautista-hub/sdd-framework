# Proposal: Session Handoff — consistencia entre chats

* *Change ID*: chg-20260613-session-handoff
* *Status*: approved
* *Source brief*: client-brief/01_original_scope.md
* *Affected modules*: .spec/, generator (01)
* *Expected code paths*: ../.spec/current-session.md, ../.spec/agent-instructions.md, ../AGENTS.md, ../sdd_framework/generator.py

2. Agregarlo como lectura obligatoria al inicio de cada chat en `agent-instructions.md`

- Actualizar `agent-instructions.md` — agregar session state como lectura obligatoria
- Actualizar `AGENTS.md` — mencionar session state
- Agregar `_session_state_text()` en generator.py + entry en _base_files()

## Expected Impact
- Nuevos chats retoman el trabajo sin pérdida de contexto
- Reducción de errores por falta de continuidad
- Dogfooding: el framework mantiene su propia traza de sesión

## Out of Scope
- Auto-generación del estado desde git
- UI web para ver el estado de sesión
- Múltiples sesiones simultáneas
