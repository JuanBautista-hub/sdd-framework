# Stable Spec: Context Summary

* *Change ID*: chg-20260613-context-summary
* *Status*: approved
* *Source brief*: client-brief/01_original_scope.md
* *Proposal path*: .spec-hub/proposals/12-context-summary.md
* *Tasks path*: .spec-hub/tasks/12-context-summary.md
* *Bound code paths*: ../.spec/context-summary.py, ../.spec/copilot-instructions.md, ../AGENTS.md, ../sdd_framework/generator.py

## Purpose
Reducir el consumo de tokens de los agentes AI generando un resumen condensado (~500-1000 tokens) del estado completo del proyecto, en lugar de leer todos los archivos raw del `.spec-hub/`.

## Scope
### Included
* .spec/context-summary.py que escanea .spec-hub/ y genera .spec/context-summary.md
* Campos: proyecto, session, proposals activas, últimos cambios, brief, arquitectura, templates, comandos
* Inclusión en _base_files() para todos los workspaces generados
* Actualización de copilot-instructions.md y AGENTS.md para priorizar el summary

### Excluded
* Auto-ejecución en commit hook
* UI web
* Versión JSON

## Business Rules
* SUM-01: El summary debe caber en ~500-1000 tokens (~700-1300 palabras)
* SUM-02: Debe generarse con `python .spec/context-summary.py`
* SUM-03: El agente debe leer el summary antes que los archivos raw

## Validation Criteria
* Script genera output sin errores
* Output contiene secciones: proyecto, session, proposals, changes, brief, arquitectura, templates, comandos
* Tests pasan
