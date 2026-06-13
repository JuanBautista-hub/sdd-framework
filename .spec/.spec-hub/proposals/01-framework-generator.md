# Proposal: SDD Framework Generator Module

* *Change ID*: chg-20260612-framework-generator
* *Status*: approved
* *Source brief*: client-brief/01_original_scope.md
* *Affected modules*: generator
* *Expected code paths*: ../sdd_framework/generator.py, ../sdd_framework/__init__.py, ../tests/test_generator.py

## Problem
Los equipos inician proyectos sin estructura estandarizada ni trazabilidad de especificaciones.

## Proposed Change
Crear un generador de workspaces SDD que produzca la estructura canónica de directorios y archivos con un solo comando.

## Implementation
* ProjectConfig dataclass con soporte multi-stack y multi-template
* _base_files() con ~40+ archivos base
* Alias normalization para stacks
* build_zip_bytes() para empaquetado ZIP portátil

## Expected Impact
* Workspaces consistentes y trazables desde el inicio
* Reducción de scaffolding manual
* Compatibilidad con Python, .NET, Node y Angular, React, Vue, Solid, Blazor

## Out of Scope
* Migración de proyectos existentes al formato SDD
* Integración con sistemas externos (GitHub, Jira)