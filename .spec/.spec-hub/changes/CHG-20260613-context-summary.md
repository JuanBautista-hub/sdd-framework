# Change Record: Context Summary

* *Change ID*: chg-20260613-context-summary
* *Date*: 2026-06-13
* *Platforms*: .spec/, Generator (Python)
* *Status*: implemented

## Summary
Creación de `.spec/context-summary.py` que genera un resumen token-eficiente (~180 tokens) del estado completo del proyecto, reduciendo ~80% del consumo de tokens de contexto en cada nuevo chat.

## Files Modified
- `.spec/context-summary.py` (created)
- `.spec/context-summary.md` (generated)
- `.spec/copilot-instructions.md` (updated — priorizar lectura del summary)
- `AGENTS.md` (updated — reference to context-summary)
- `sdd_framework/generator.py` (added `_context_summary_text()` + entry in `_base_files()` + updated `_copilot_instructions_text()`)

## Build Status
- `python -m pytest` — 31 passed
- `.spec/check-pre-implement.py` — PASSED
- `.spec/context-summary.py` — generates 180 tokens

## Acceptance Criteria
- [x] Script genera summary sin errores
- [x] Output ~180 tokens
- [x] Secciones: proyecto, session, proposals, changes, brief, templates, comandos
- [x] copilot-instructions.md prioriza lectura del summary
- [x] AGENTS.md referencia el summary
- [x] Generador incluye script en todos los templates
- [x] Tests pasan

## Pre-Deploy Checklist
- [x] Tests pasan
- [x] Script funcional en Windows
- [x] Sin regresiones

## Sign-Offs
- Developer: AI Agent
- Date: 2026-06-13
