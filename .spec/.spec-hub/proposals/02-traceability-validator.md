# Proposal: Traceability Validator Module

* *Change ID*: chg-20260612-traceability-validator
* *Status*: approved
* *Source brief*: client-brief/01_original_scope.md
* *Affected modules*: validator
* *Expected code paths*: ../sdd_framework/validator.py, ../tests/test_validator.py

## Problem
No hay forma automática de verificar que las propuestas, tareas y estables estén alineadas y trazables.

## Proposed Change
Crear un validador que escanee el workspace, parse metadatos de archivos Markdown y cruce Change IDs entre proposals, tasks y stable specs.

## Implementation
* validate_spec_traceability(root) en validator.py
* Parseo de metadatos: Change ID, Status, Source brief, Affected modules
* Cross-referencing proposals <> tasks <> stable
* Retorno de Result {errors, warnings}

## Expected Impact
* Trazabilidad puntual entre especificaciones
* Detección temprana de inconsistencias
* Base para gates de calidad en el pipeline SDD

## Out of Scope
* Validación semántica del contenido Markdown
* Fix automático de errores