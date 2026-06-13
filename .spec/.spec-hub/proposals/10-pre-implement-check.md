# Proposal: Pre-Implementation Check Script

* *Change ID*: chg-20260613-pre-implement-check
* *Status*: approved
* *Source brief*: client-brief/01_original_scope.md
* *Affected modules*: generator (01), .spec/
* *Expected code paths*: ../.spec/check-pre-implement.py, ../sdd_framework/generator.py

## Problem
El flujo SDD (proposal → tasks → stable → implement) no tiene validación automática. Los agentes pueden saltarse pasos (ej: implementar sin stable) sin que el framework lo detecte. La Phase 6 (dogfooding) del roadmap requiere que el framework se valide a sí mismo.

## Proposed Change
1. Crear `.spec/check-pre-implement.py` — script que verifica:
   - Para cada Change ID, si proposal/tasks/stable existe en estado approved
   - Que el orden sea respetado (no stable sin tasks, no tasks sin proposal)
   - Error level 0 = PASS, 1 = FAIL
2. Incluirlo en `_base_files()` del generador para que todos los workspaces generados lo tengan

## Implementation
- Crear `.spec/check-pre-implement.py`
- Agregar `_pre_implement_check_text()` en generator.py
- Agregar entry en `_base_files()`: `.spec/check-pre-implement.py`

## Expected Impact
- Validación automática del flujo SDD antes de implementar
- Todos los workspaces nuevos incluyen el check
- Dogfooding: el framework se valida a sí mismo

## Out of Scope
- Integración con git hooks
- UI web para el check
- Auto-fix de violaciones
