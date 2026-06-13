# Tasks: CLI Tool

* *Change ID*: chg-20260612-cli-tool
* *Status*: approved
* *Proposal path*: .spec-hub/proposals/05-cli-tool.md
* *Target code paths*: ../sdd_framework/cli.py

## Analysis
* [x] Definir interfaz de argumentos CLI
* [x] Integrar con generator.py para output local y ZIP

## Implementation
* [x] Crear cli.py con argparse
* [x] Argumentos: --name, --backend, --frontend, --deployment, --output, --local-path
* [x] Modo local: genera archivos en disco
* [x] Modo zip: genera ZIP en disco

## Validation
* [x] Test: CLI genera estructura correcta con argumentos válidos
* [x] Test: CLI produce ZIP válido

## Deliverable
* CLI tool funcional