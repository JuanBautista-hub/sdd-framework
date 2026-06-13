# Proposal: Context Summary — ahorro de tokens en cada chat

* *Change ID*: chg-20260613-context-summary
* *Status*: approved
* *Source brief*: client-brief/01_original_scope.md
* *Affected modules*: .spec/, generator (01)
* *Expected code paths*: ../.spec/context-summary.py, ../.spec/copilot-instructions.md, ../AGENTS.md, ../sdd_framework/generator.py

## Problem
Cada nuevo chat con un agente AI requiere leer todos los archivos del `.spec-hub/` (constitución, brief, arquitectura, producto, proposals, tasks, stable, comandos). Esto suma ~5000-10000+ tokens por sesión solo para entender el estado actual. La mayor parte se descarta porque el agente solo necesita el resumen.

## Proposed Change
1. Crear `.spec/context-summary.py` — script que escanea `.spec-hub/` y genera `.spec/context-summary.md` con una vista condensada (~500-1000 tokens):
   - Proyecto: nombre, stack, template
   - Session state activo
   - Proposals activas (Change ID + status)
   - Últimos cambios (últimos 3 CHG)
   - Brief resumen (una línea)
   - Arquitectura resumen (una línea)
   - Templates disponibles
   - Comandos SDD (lista compacta)
2. Incluir en `_base_files()` del generador
3. Actualizar `copilot-instructions.md` y `AGENTS.md` para que el agente lea el summary primero

## Implementation
- Crear `.spec/context-summary.py` con parseo de metadatos y generación de markdown
- Agregar `_context_summary_text()` en generator.py + entry en _base_files()
- Actualizar copilot-instructions.md: "lee context-summary.md, no los archivos raw"
- Actualizar AGENTS.md: referenciar el summary

## Expected Impact
- Reducción de ~80% tokens de contexto por chat
- El agente se pone al día en segundos
- Dogfooding: el framework se optimiza a sí mismo

## Out of Scope
- Auto-ejecución del script en cada commit
- UI web para el summary
- Versión JSON del summary
