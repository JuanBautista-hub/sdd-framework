# Stable Spec: Traceability Validator

* *Change ID*: chg-20260612-traceability-validator
* *Status*: approved
* *Source brief*: client-brief/01_original_scope.md
* *Proposal path*: .spec-hub/proposals/02-traceability-validator.md
* *Tasks path*: .spec-hub/tasks/02-traceability-validator.md
* *Bound code paths*: ../sdd_framework/validator.py

## Purpose
Validar automáticamente que un workspace SDD cumple con la trazabilidad requerida.

## Scope
### Included
* Verificar existencia de client-brief/, proposals/, tasks/, stable/
* Parseo de metadatos: Change ID, Status, Source brief, Affected modules
* Cross-referencing proposals <> tasks <> stable por Change ID
* Validación de kebab-case en IDs
* Reporte separado de errors y warnings

### Excluded
* Validación semántica del contenido Markdown
* Corrección automática de errores
* Validación de links internos

## Business Rules
* VAL-01: Deben existir client-brief/, proposals/, tasks/ y stable/
* VAL-02: Change IDs deben coincidir cruzadamente
* VAL-03: IDs en kebab-case
* VAL-04: Errors y warnings se reportan por separado

## API
* validate_spec_traceability(root) -> Result {errors: list[str], warnings: list[str]}

## Validation Criteria
* Workspace inválido produce errors detectables
* Workspace válido pasa sin errors
* Cross-referencing detecta IDs huérfanos