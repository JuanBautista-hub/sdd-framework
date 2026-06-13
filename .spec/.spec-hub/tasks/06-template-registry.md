# Tasks: Template Registry y Refactor de Workspace Generator

* *Change ID*: chg-20260612-template-registry
* *Status*: implementation-completed
* *Proposal path*: .spec-hub/proposals/06-template-registry.md
* *Target code paths*: ../sdd_framework/registry.py, ../sdd_framework/_blank.py, ../sdd_framework/_demo_login.py, ../sdd_framework/_demo_console.py, ../sdd_framework/_demo_existing.py, ../sdd_framework/_demo_jira.py, ../sdd_framework/generator.py, ../sdd_framework/cli.py, ../sdd_framework/__init__.py, ../AGENTS.md

## Analysis
* [x] Diseñar TemplateProvider ABC y TemplateRegistry
* [x] Identificar boundaries entre código común y código por template
* [x] Definir formato de TemplateManifest

## Implementation
* [x] Crear registry.py con TemplateProvider, TemplateRegistry, TemplateManifest
* [x] Extraer BlankTemplate a _blank.py
* [x] Extraer DemoLoginTemplate a _demo_login.py
* [x] Extraer DemoConsoleTemplate a _demo_console.py
* [x] Extraer DemoExistingTemplate a _demo_existing.py
* [x] Extraer DemoJiraTemplate a _demo_jira.py
* [x] Refactorizar _base_files() para usar registry
* [x] Actualizar _validate_config() para usar registry en vez de TEMPLATE_TYPES hardcoded
* [x] Añadir --template flag al CLI
* [x] Registrar templates en __init__.py
* [x] Eliminar funciones _demo_*_files() de generator.py (~900 LOCs)
* [x] Mejorar resolve_workspace_root() con BFS recursivo

## Validation
* [x] Test: blank template genera estructura completa
* [x] Test: demo_login genera archivos de autenticación (con y sin SolidJS)
* [x] Test: demo_console genera CLI demo
* [x] Test: demo_existing genera inventario de proyectos
* [x] Test: build_zip_bytes produce ZIP válido
* [x] Test: invalid local path rechazado
* [x] Test: workspace file roundtrip vía API
* [x] Test: workspace auto-resolución de project folder
* [x] Test: web API genera todos los templates
* [x] Test: CLI --template demo_login genera output correcto
* [x] Todos los tests existentes (30) siguen pasando

## Deliverable
* Template Registry funcional con 5 templates aislados, CLI completo, y 30/30 tests verdes
