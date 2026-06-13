# Stable Spec: Template Registry y Refactor de Workspace Generator

* *Change ID*: chg-20260612-template-registry
* *Status*: approved
* *Source brief*: client-brief/01_original_scope.md
* *Proposal path*: .spec-hub/proposals/06-template-registry.md
* *Tasks path*: .spec-hub/tasks/06-template-registry.md
* *Bound code paths*: ../sdd_framework/registry.py, ../sdd_framework/_blank.py, ../sdd_framework/_demo_login.py, ../sdd_framework/_demo_console.py, ../sdd_framework/_demo_existing.py, ../sdd_framework/_demo_jira.py, ../sdd_framework/generator.py, ../sdd_framework/cli.py

## Purpose
Desacoplar la lógica de templates en un registro extensible, permitiendo añadir nuevos templates sin modificar el core del generador.

## Scope
### Included
* TemplateProvider ABC con manifest() y extra_files(config)
* TemplateRegistry (singleton) con register(), get(), all()
* 5 templates aislados en archivos separados: BlankTemplate, DemoLoginTemplate, DemoConsoleTemplate, DemoExistingTemplate, DemoJiraTemplate
* Cada template define su propio conjunto de archivos .spec-hub/ sin tocar generator.py
* CLI --template flag (blank por defecto)
* resolve_workspace_root() con búsqueda BFS hasta 5 niveles de profundidad
* _validate_config() consulta el registry dinámicamente
* _base_files() unifica common + template extras con merge dict

### Excluded
* Plugins externos vía pip install
* UI en frontend para gestionar templates
* Validación de consistencia entre templates

## Business Rules
* REG-01: Todo template debe implementar TemplateProvider y registrarse antes de usarse
* REG-02: template_type se valida contra TemplateRegistry.get()
* REG-03: Los archivos del template tienen prioridad sobre los comunes (merge por clave)
* REG-04: El registro ocurre automáticamente al importar sdd_framework

## API
* TemplateRegistry.register(provider) — registra un template
* TemplateRegistry.get(template_type) — obtiene un provider
* TemplateRegistry.all() — lista todos los manifests
* provider.manifest() — metadatos del template
* provider.extra_files(config) — archivos específicos del template

## Validation Criteria
* 5 templates registrados producen el mismo output que antes del refactor
* CLI --template demo_login genera auth-mvp files correctamente
* resolve_workspace_root() encuentra SddTemplate.vstemplate en subdirectorios anidados
* Tests existentes (30) pasan sin modificaciones
