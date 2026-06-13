# Framework Architecture

## Purpose
Define the global architecture shared by all generated projects. This file is the base contract before any demo-specific architecture.

## Global Layers
- Presentation: web, console, or future UI variants.
- Application: use cases, commands, orchestration.
- Domain: business rules and invariants.
- Infrastructure: persistence, external adapters, and runtime-specific glue.

## Framework Rules
- Use generators and templates before hand-written scaffolding.
- Keep demo-specific files separate from framework-wide contracts.
- Reuse patterns: Factory, Adapter, Repository, Service, Strategy, Composition.
- Maintain a single source of truth for architecture decisions.

## Demo-Specific Overlays
- Demo login adds auth workflow architecture.
- Demo console adds terminal-first command architecture.
