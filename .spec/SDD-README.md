# SDD Template

Generated template for Spec-Driven Development.

- Project: sdd-framework
- Backend: Python (FastAPI)
- Frontend: Angular
- Deployment: local
- Template: demo_existing
- Description: Framework generador de workspaces SDD con trazabilidad completa. Dogfoodea su propia metodología.

## UI Guide
- Blank template: start from the canonical SDD scaffold.
- Demo login template: start from the authentication sample with login, roles, recovery, and lockout.
- Demo console template: start from the terminal-first sample with commands, persistence, and no browser UI. Default backend is .NET 10 (Console).
- Demo existing projects template: start from a technology-agnostic inventory of existing projects, their stack, ownership, status, and risk.
- Prefer generated scaffolds and design patterns over ad-hoc custom code.

## Execution Contract
- Read the client brief in order before changing anything.
- Create a proposal and tasks before adding a new module.
- Update stable specs only after the proposal is accepted.
- If scope is unclear, stop and ask one short question.

## Global Architecture
- Read `.spec-hub/architecture/framework-architecture.md` for the global architecture contract.
- `.spec-hub/architecture/sdd-framework-architecture.md` contains the actual architecture of this framework generator.

## Commands
- Use `/brief read`, `/proposal create`, `/task split`, `/stable update`, `/module new`, `/implement`, `/verify`, and `/commit suggest` as the official framework commands.

## OpenCode Prompt
- Paste the prompt shown in `/guide` to force the framework flow before implementing changes.

## Demo Architecture
- Backend: FastAPI and Pydantic.
- Frontend: Angular 20.
- UI: Tailwind CSS utility classes.
- Patterns: Factory, Adapter, Repository, Service, Strategy, and Composition.

## Project Modules
- 01: Workspace Generator (generator.py) — crea la estructura canónica SDD.
- 02: Traceability Validator (validator.py) — cruza proposals, tasks y stable specs.
- 03: Web API (sdd_web.py) — REST API para UI y consumidores externos.
- 04: Frontend Workspace (frontend/) — Angular SPA con editor Markdown y paleta de comandos.
- 05: CLI Tool (cli.py) — generación desde terminal.
