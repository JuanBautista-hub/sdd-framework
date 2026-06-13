# Stable Spec: CLI Tool

* *Change ID*: chg-20260612-cli-tool
* *Status*: approved
* *Source brief*: client-brief/01_original_scope.md
* *Proposal path*: .spec-hub/proposals/05-cli-tool.md
* *Tasks path*: .spec-hub/tasks/05-cli-tool.md
* *Bound code paths*: ../sdd_framework/cli.py

## Purpose
Generar workspaces SDD desde la terminal.

## Scope
### Included
* Argumentos: --name, --backend, --frontend, --deployment, --output, --local-path
* Modo local: escribe archivos en disco
* Modo zip: escribe archivo .zip

### Excluded
* Modo interactivo
* Watch mode
* Pipe de stdin

## CLI Interface
```
python -m sdd_framework.cli --name <name> --backend <backend> --frontend <frontend> [--deployment local|zip] [--output <dir>] [--local-path <path>]
```

## Validation Criteria
* CLI genera estructura correcta en ambos modos
* ZIP generado contiene todos los archivos esperados
* Argumentos inválidos producen error claro