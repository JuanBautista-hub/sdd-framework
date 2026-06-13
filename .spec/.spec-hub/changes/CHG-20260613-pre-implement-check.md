# Change Record: Pre-Implementation Check Script

* *Change ID*: chg-20260613-pre-implement-check
* *Date*: 2026-06-13
* *Platforms*: Generator (Python), .spec/
* *Status*: implemented

## Summary
Creación del script `.spec/check-pre-implement.py` que valida el orden SDD (proposal → tasks → stable → implement) antes de implementar cambios. Incluido en `_base_files()` del generador para que todos los workspaces generados lo tengan.

## Files Modified
- `.spec/check-pre-implement.py` (created)
- `sdd_framework/generator.py` (added `_pre_implement_check_text()` + entry in `_base_files()`)

## Build Status
- `python -m pytest` — 31 passed
- `.spec/check-pre-implement.py` — detects 3 real violations in current project

## Acceptance Criteria
- [x] Script corre sin crash
- [x] Detecta violaciones de orden SDD
- [x] Tests pasan
- [x] Generador incluye el script en _base_files()

## Pre-Deploy Checklist
- [x] Tests pasan
- [x] Script funcional en Windows
- [x] Sin regresiones en generador

## Sign-Offs
- Developer: AI Agent
- Date: 2026-06-13
