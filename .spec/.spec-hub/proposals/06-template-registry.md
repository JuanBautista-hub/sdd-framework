# Proposal: Template Registry y Refactor de Workspace Generator

* *Change ID*: chg-20260612-template-registry
* *Status*: approved
* *Source brief*: client-brief/01_original_scope.md
* *Affected modules*: generator, cli, validator
* *Expected code paths*: ../sdd_framework/generator.py, ../sdd_framework/registry.py, ../sdd_framework/cli.py, ../tests/test_generator.py, ../AGENTS.md

## Problem

1. `_base_files()` en generator.py es una función monolítica (~500 LOCs) que mezcla lógica de 5 templates en un solo dict. Añadir un nuevo template implica modificar código central y aumenta el riesgo de regression.
2. El CLI no expone `--template`, aunque `ProjectConfig.template_type` existe y el API web lo soporta. Los usuarios de CLI solo pueden generar workspaces `blank`.
3. `resolve_workspace_root()` solo busca 1 nivel de profundidad, fallando si el workspace está anidado más adentro.

## Proposed Change

Refactorizar el sistema de templates en un **Template Registry** desacoplado, exponer `--template` en CLI, y mejorar la resolución de workspace root con búsqueda recursiva.

## Implementation

### A. Template Registry (registry.py)

```
sdd_framework/
  registry.py          # TemplateProvider ABC, TemplateRegistry, TemplateManifest
  _blank.py            # BlankTemplate -> extra_files()
  _demo_login.py       # DemoLoginTemplate -> extra_files()
  _demo_console.py     # DemoConsoleTemplate -> extra_files()
  _demo_existing.py    # DemoExistingTemplate -> extra_files()
  _demo_jira.py        # DemoJiraTemplate -> extra_files()
  generator.py         # Simplificado: base común + registry.get(template).extra_files()
```

- `TemplateProvider` (ABC) con métodos `manifest()` y `extra_files(config)`.
- `TemplateRegistry` (singleton) con `register()`, `get()`, `all()`.
- Cada template existente migra a su propia clase en archivo separado.
- `_base_files()` se reduce a: archivos comunes + `registry.get(template_type).extra_files(config)`.
- `_validate_config()` consulta el registry en vez de `TEMPLATE_TYPES` hardcoded.

### B. CLI --template

```python
parser.add_argument("--template", default="blank",
                    choices=["blank", "demo_login", "demo_console",
                             "demo_existing", "demo_jira"])
```

### C. resolve_workspace_root() recursivo

```python
def resolve_workspace_root(root: Path, max_depth: int = 3) -> Path | None:
    resolved = root.resolve()
    if not resolved.exists():
        return None
    # BFS hasta max_depth niveles
    queue = [(resolved, 0)]
    candidates = []
    while queue and len(candidates) <= 1:
        current, depth = queue.pop(0)
        if (current / "SddTemplate.vstemplate").exists():
            return current
        if depth < max_depth:
            for child in current.iterdir():
                if child.is_dir() and not child.name.startswith("."):
                    queue.append((child, depth + 1))
    return resolved  # fallback
```

## Expected Impact

- Añadir un template nuevo: crear una clase en un archivo nuevo y registrar → sin tocar generator.py
- CLI ahora funcionalmente completa vs API web
- Mejor experiencia de usuario: apuntar a cualquier carpeta padre y que el sistema encuentre el workspace
- Tests unitarios por template (más fáciles de escribir y mantener)

## Out of Scope

- Migración de templates existentes a formato plugin externo (pip install)
- UI en frontend para gestionar templates
- Validación de consistencia entre templates

## Migration Path

1. Crear `registry.py` con ABC y registry
2. Migrar un template a la vez (empezar por `blank` que es el más simple)
3. Mantener `_base_files()` temporalmente como wrapper que delega al registry
4. Una vez migrados todos, eliminar `_base_files()` y las funciones `_demo_*_files()`
5. Actualizar `AGENTS.md` con la nueva arquitectura
