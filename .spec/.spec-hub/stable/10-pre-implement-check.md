# Stable Spec: Pre-Implementation Check Script

* *Change ID*: chg-20260613-pre-implement-check
* *Status*: approved
* *Source brief*: client-brief/01_original_scope.md
* *Proposal path*: .spec-hub/proposals/10-pre-implement-check.md
* *Tasks path*: .spec-hub/tasks/10-pre-implement-check.md
* *Bound code paths*: ../.spec/check-pre-implement.py, ../sdd_framework/generator.py

## Purpose
Proveer validación automática del orden SDD (proposal → tasks → stable → implement) antes de implementar cambios, como parte del dogfooding del framework (Phase 6 del roadmap).

## Scope
### Included
* Script .spec/check-pre-implement.py que parsea metadatos y verifica orden
* Integración en generator.py → _base_files() → todos los workspaces generados
* Exit code 0 = PASS, 1 = FAIL

### Excluded
* Git hooks
* UI web
* Auto-fix

## Business Rules
* CHK-01: Si stable está approved, tasks debe estar approved también
* CHK-02: Si tasks está approved, proposal debe estar approved también
* CHK-03: Todos los workspaces generados incluyen el script

## API
* `python .spec/check-pre-implement.py` → exit 0 (PASS) o 1 (FAIL)

## Validation Criteria
* Script se ejecuta sin crash
* Detecta violaciones reales en el proyecto actual
* Tests pasan
