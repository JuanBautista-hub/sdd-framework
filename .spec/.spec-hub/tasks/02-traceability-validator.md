# Tasks: Traceability Validator

* *Change ID*: chg-20260612-traceability-validator
* *Status*: approved
* *Proposal path*: .spec-hub/proposals/02-traceability-validator.md
* *Target code paths*: ../sdd_framework/validator.py, ../tests/test_validator.py

## Analysis
* [x] Definir metadatos mínimos requeridos en archivos Markdown
* [x] Diseñar algoritmo de cross-referencing por Change ID
* [x] Definir estructura Result {errors, warnings}

## Implementation
* [x] Crear validator.py con validate_spec_traceability(root)
* [x] Parsear Change ID, Status, Source brief, Affected modules
* [x] Validar existencia de directorios obligatorios
* [x] Cross-referencing proposals <> tasks <> stable
* [x] Validar kebab-case en IDs

## Validation
* [x] Test: missing client-brief/ genera error
* [x] Test: campo Change ID faltante genera error
* [x] Test: cross-reference inválido genera error
* [x] Test: workspace válido pasa sin errores
* [x] Test: warnings no bloquean validación

## Deliverable
* validator.py funcional con cobertura de tests