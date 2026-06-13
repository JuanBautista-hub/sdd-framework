# SDD Framework Architecture

## Purpose
Define la arquitectura del framework generador SDD. Este documento describe los componentes reales del proyecto.

## System Layers

```
┌─────────────────────────────────────────────┐
│                Frontend (Angular 20)          │
│  HomePage | CreatePage | GuidePage           │
│  OpenPage | WorkspacePage (editor+preview)   │
└──────────────────────┬──────────────────────┘
                       │ HTTP (REST)
┌──────────────────────▼──────────────────────┐
│              Web API (FastAPI)                │
│  /generate | /workspace-files | /workspace-file│
│  /validate                                   │
└──────────┬───────────────────┬───────────────┘
           │                   │
┌──────────▼──────────┐ ┌────▼──────────────┐
│   Generator         │ │   Validator        │
│   (generator.py)    │ │   (validator.py)   │
│   - ProjectConfig   │ │   - parse MD       │
│   - _base_files     │ │   - cross-ref IDs  │
│   - ZIP builder     │ │   - errors/warnings│
└─────────────────────┘ └───────────────────┘
           │
┌──────────▼──────────┐
│   CLI (cli.py)       │
│   argparse           │
│   local / zip output │
└─────────────────────┘
```

## Components

### Generator (sdd_framework/generator.py)
- ProjectConfig dataclass frozen
- _base_files() retorna ~40+ archivos base
- Soporta 5 templates: blank, demo_login, demo_console, demo_existing, demo_jira
- Alias normalization para stacks
- build_zip_bytes() para empaquetado ZIP

### Validator (sdd_framework/validator.py)
- validate_spec_traceability(root)
- Parsea metadatos: Change ID, Status, Source brief, Affected modules
- Cross-referencing proposals <> tasks <> stable
- Retorna Result {errors: [...], warnings: [...]}

### Web API (sdd_web.py)
- FastAPI con CORS para localhost:4200
- 5 endpoints REST
- Auto-resolve workspace root

### Frontend (frontend/)
- Angular 20 standalone components
- Tailwind CSS theme
- 5 rutas: /, /create, /guide, /open, /workspace
- localStorage persistence
- Custom Markdown renderer

### CLI (sdd_framework/cli.py)
- argparse CLI
- Soporta local y zip deployment

## Patterns
- Factory (template selection)
- Strategy (per-template file generation)
- Adapter (stack alias normalization)
- Frozen config (ProjectConfig)

## Data Flow
1. User config → Generator → Workspace files on disk or ZIP
2. Workspace files → API → Frontend tree/editor
3. User edits → API → Workspace files (auto-save)
4. User validates → API → Validator → Errors/Warnings
