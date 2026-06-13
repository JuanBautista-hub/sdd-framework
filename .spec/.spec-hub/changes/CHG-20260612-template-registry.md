# Change Record: Template Registry y Refactor de Workspace Generator

- **Change ID:** CHG-20260612-template-registry
- **Fecha:** 2026-06-12
- **Responsable:** SDD Framework Team

## Resumen del Cambio
Refactor del sistema de templates en un Template Registry desacoplado, exposición de `--template` en CLI, y mejora de `resolve_workspace_root()` con búsqueda BFS recursiva.

## Plataformas Afectadas
- Backend Python (sdd_framework/registry.py, sdd_framework/generator.py, sdd_framework/cli.py, sdd_framework/__init__.py)
- 5 nuevos módulos de template (sdd_framework/_blank.py, _demo_login.py, _demo_console.py, _demo_existing.py, _demo_jira.py)

## Archivos Modificados
- sdd_framework/registry.py (nuevo)
- sdd_framework/_blank.py (nuevo)
- sdd_framework/_demo_login.py (nuevo)
- sdd_framework/_demo_console.py (nuevo)
- sdd_framework/_demo_existing.py (nuevo)
- sdd_framework/_demo_jira.py (nuevo)
- sdd_framework/generator.py (refactor _base_files, _validate_config, resolve_workspace_root; eliminadas 4 funciones _demo_*_files)
- sdd_framework/cli.py (añadido --template)
- sdd_framework/__init__.py (registro de templates)
- AGENTS.md (layout actualizado, CLI example, architecture notes)

## Criterios de Aceptación Cumplidos
- Template Registry con TemplateProvider ABC, TemplateRegistry, TemplateManifest
- 5 templates aislados en archivos separados (blank, demo_login, demo_console, demo_existing, demo_jira)
- CLI soporta --template (blank por defecto)
- resolve_workspace_root() busca recursivamente hasta 5 niveles de profundidad
- _base_files() simplificado: common + registry.get().extra_files()
- _validate_config() usa registry en vez de TEMPLATE_TYPES hardcoded
- Eliminadas ~900 LOCs de generator.py (funciones _demo_*_files)
- 30/30 tests pasando
- AGENTS.md actualizado con nueva arquitectura

## Sign-off
- **Aprobado por:** SDD Framework Team
- **Fecha:** 2026-06-12
