# Stable Spec: SDD Framework Generator

* *Change ID*: chg-20260612-framework-generator
* *Status*: approved
* *Source brief*: client-brief/01_original_scope.md
* *Proposal path*: .spec-hub/proposals/01-framework-generator.md
* *Tasks path*: .spec-hub/tasks/01-framework-generator.md
* *Bound code paths*: ../sdd_framework/generator.py, ../sdd_framework/__init__.py

## Purpose
Generar workspaces SDD estandarizados con trazabilidad completa desde el momento de creación.

## Scope
### Included
* ProjectConfig con project_name, backend_stack, frontend_stack, deployment_method, output_dir, local_path, discovery, template_type
* Generación de ~40+ archivos base (SDD-README, .spec-hub/, .ai-core/, starter code)
* 5 templates: blank, demo_login, demo_console, demo_existing, demo_jira
* 3 backends: python, dotnet, node
* 5 frontends: react, angular, vue, solid, blazor
* Alias normalization (ej. "Python (FastAPI)" -> "python")
* build_zip_bytes() para empaquetado ZIP
* CLI integration

### Excluded
* Migración de proyectos existentes a SDD
* Integración con VCS (git init)
* IDE-specific configuration

## Business Rules
* GEN-01: output_dir se crea si no existe
* GEN-02: Cada workspace incluye .spec/SDD-README.md y .spec/.spec-hub/ completo
* GEN-03: Los stacks se normalizan por alias
* GEN-04: Los templates definen archivos adicionales a la base común

## API
* generate_project(config) — genera en disco
* build_zip_bytes(config) — genera ZIP en memoria
* list_generated_files(config) — lista archivos generados

## Validation Criteria
* Templates generan estructura completa verificable
* Alias normalization funciona para todos los stacks soportados
* ZIP descargable contiene todos los archivos esperados