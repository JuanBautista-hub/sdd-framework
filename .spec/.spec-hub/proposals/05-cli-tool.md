# Proposal: CLI Tool Module

* *Change ID*: chg-20260612-cli-tool
* *Status*: approved
* *Source brief*: client-brief/01_original_scope.md
* *Affected modules*: cli
* *Expected code paths*: ../sdd_framework/cli.py

## Problem
Los desarrolladores necesitan generar proyectos SDD desde la terminal para automatización y scripting.

## Proposed Change
Crear una interfaz CLI con argparse para generar workspaces SDD localmente o empaquetar en ZIP.

## Implementation
* Argumentos: --name, --backend, --frontend, --deployment, --output, --local-path
* Soporte para deployment local y zip
* Integración con generator.py

## Expected Impact
* Generación rápida desde terminal
* Ideal para CI/CD y automatización
* Misma funcionalidad que la API/web en modo heads-up

## Out of Scope
* CLI interactivo (solo argumentos)
* Watch mode