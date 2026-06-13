# Tasks: Pre-Implementation Check Script

* *Change ID*: chg-20260613-pre-implement-check
* *Status*: implementation-completed
* *Proposal path*: .spec-hub/proposals/10-pre-implement-check.md
* *Target code paths*: ../.spec/check-pre-implement.py, ../sdd_framework/generator.py

## Analysis
* [x] Identificar reglas de validación: orden proposal → tasks → stable, matching Change IDs
* [x] Determinar ubicación del script: .spec/check-pre-implement.py
* [x] Definir API: exit code 0 = PASS, 1 = FAIL

## Implementation
* [x] Crear .spec/check-pre-implement.py con parseo de metadatos y validación de orden
* [x] Agregar _pre_implement_check_text() en generator.py
* [x] Agregar entry .spec/check-pre-implement.py en _base_files()

## Validation
* [ ] Script corre sin errores (excepto violaciones esperadas)
* [ ] python -m pytest pasa
* [ ] npm start compila (frontend no afectado)

## Deliverable
* .spec/check-pre-implement.py funcional
* Generador incluye el script en todos los templates
