# Proposal: Context Summary — ahorro de tokens en cada chat

* *Change ID*: chg-20260613-context-summary
* *Status*: approved
* *Source brief*: client-brief/01_original_scope.md
* *Affected modules*: .spec/, generator (01)
* *Expected code paths*: ../.spec/context-summary.py, ../.spec/agent-instructions.md, ../AGENTS.md, ../sdd_framework/generator.py

3. Actualizar `agent-instructions.md` y `AGENTS.md` para que el agente lea el summary primero

- Actualizar agent-instructions.md: "lee context-summary.md, no los archivos raw"
- Actualizar AGENTS.md: referenciar el summary

## Expected Impact
- Reducción de ~80% tokens de contexto por chat
- El agente se pone al día en segundos
- Dogfooding: el framework se optimiza a sí mismo

## Out of Scope
- Auto-ejecución del script en cada commit
- UI web para el summary
- Versión JSON del summary
