# Proposal: Session Handoff — consistencia entre chats

* *Change ID*: chg-20260613-session-handoff
* *Status*: approved
* *Source brief*: client-brief/01_original_scope.md
* *Affected modules*: .spec/, generator (01)
* *Expected code paths*: ../.spec/current-session.md, ../.spec/copilot-instructions.md, ../AGENTS.md, ../sdd_framework/generator.py

## Problem
Cada nuevo chat con un agente AI empieza sin contexto de la sesión anterior. No sabe qué Change ID estaba activo, en qué paso del flujo SDD iba, cuál era el último commit, ni qué decisión se tomó. Esto fuerza al usuario a re-explicar todo.

## Proposed Change
1. Crear `.spec/current-session.md` — archivo de estado que registra:
   - Active Change ID
   - Current workflow step (proposal / tasks / stable / implement / verify / complete)
   - Last action + commit SHA
   - Next action needed
   - Decisions / blockers
2. Agregarlo como lectura obligatoria al inicio de cada chat en `copilot-instructions.md`
3. Referenciarlo en `AGENTS.md`
4. Incluir el template en `_base_files()` para todos los workspaces generados

## Implementation
- Crear `.spec/current-session.md` con template de estado
- Actualizar `copilot-instructions.md` — agregar session state como lectura obligatoria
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
