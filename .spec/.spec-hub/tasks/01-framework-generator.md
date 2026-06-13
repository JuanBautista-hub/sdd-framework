# Tasks: SDD Framework Generator

* *Change ID*: chg-20260612-framework-generator
* *Status*: approved
* *Proposal path*: .spec-hub/proposals/01-framework-generator.md
* *Target code paths*: ../sdd_framework/generator.py, ../sdd_framework/__init__.py, ../tests/test_generator.py

## Analysis
* [x] Definir estructura del ProjectConfig dataclass
* [x] Identificar archivos base comunes a todos los templates
* [x] Definir alias de stacks y su normalización
* [x] Diseñar sistema de templates (blank, demo_login, demo_console, demo_existing, demo_jira)

## Implementation
* [x] Crear generator.py con ProjectConfig y _base_files()
* [x] Implementar generación de ~40+ archivos del workspace
* [x] Soportar 3 backends (python, dotnet, node) y 5 frontends (react, angular, vue, solid, blazor)
* [x] Normalización de alias de stacks
* [x] Implementar build_zip_bytes() para empaquetado
* [x] Implementar list_generated_files() y helpers de workspace

## Validation
* [x] Test: blank template genera estructura completa
* [x] Test: demo_login genera archivos de autenticación
* [x] Test: demo_console genera CLI demo
* [x] Test: demo_existing genera inventario de proyectos
* [x] Test: build_zip_bytes produce ZIP válido
* [x] Test: output_dir se crea si no existe

## Deliverable
* generator.py funcional con cobertura de tests