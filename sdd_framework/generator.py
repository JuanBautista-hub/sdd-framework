from __future__ import annotations

import io
import json
from datetime import date
import zipfile
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

from .registry import TemplateRegistry


BACKEND_STACKS = {"dotnet", "dotnet-cli", "python", "python-cli", "node", "node-cli"}
FRONTEND_STACKS = {"react", "angular", "blazor", "vue", "solid", "console"}
TEMPLATE_TYPES = {"blank", "demo_login", "demo_console", "demo_existing", "demo_jira"}

BACKEND_ALIASES = {
    ".net 10": "dotnet",
    ".net 10 (console)": "dotnet-cli",
    "dotnet": "dotnet",
    "dotnet (console)": "dotnet-cli",
    "dotnet cli": "dotnet-cli",
    "c#": "dotnet",
    "net10": "dotnet",
    "python": "python",
    "python (fastapi)": "python",
    "python (console)": "python-cli",
    "python cli": "python-cli",
    "fastapi": "python",
    "node": "node",
    "node.js": "node",
    "node.js (typescript)": "node",
    "node (console)": "node-cli",
    "node cli": "node-cli",
    "typescript": "node",
}

TEMPLATE_ALIASES = {
    "blank": "blank",
    "demo": "demo_login",
    "demo login": "demo_login",
    "demo_login": "demo_login",
    "login demo": "demo_login",
    "demo console": "demo_console",
    "demo_console": "demo_console",
    "console demo": "demo_console",
    "demo existing": "demo_existing",
    "demo_existing": "demo_existing",
    "existing projects": "demo_existing",
    "existing project": "demo_existing",
    "project inventory": "demo_existing",
    "demo jira": "demo_jira",
    "demo_jira": "demo_jira",
    "demo full": "demo_jira",
    "demo epic": "demo_jira",
    "jira demo": "demo_jira",
}

FRONTEND_ALIASES = {
    "react": "react",
    "react (typescript)": "react",
    "angular": "angular",
    "blazor": "blazor",
    "vue": "vue",
    "vue.js": "vue",
    "solid": "solid",
    "solid.js": "solid",
    "solidjs": "solid",
    "console": "console",
    "cli": "console",
    "terminal": "console",
}


@dataclass(frozen=True)
class ProjectConfig:
    project_name: str
    backend_stack: str
    frontend_stack: str
    deployment_method: str
    output_dir: Path
    local_path: Path | None = None
    discovery: dict[str, str] | None = None
    template_type: str = "blank"


def _normalize_stack(value: str) -> str:
    return value.strip().lower()


def _normalize_backend(value: str) -> str:
    normalized = _normalize_stack(value)
    return BACKEND_ALIASES.get(normalized, normalized)


def _normalize_frontend(value: str) -> str:
    normalized = _normalize_stack(value)
    return FRONTEND_ALIASES.get(normalized, normalized)


def _normalize_template_type(value: str) -> str:
    normalized = _normalize_stack(value)
    return TEMPLATE_ALIASES.get(normalized, normalized)


def _effective_frontend_stack(config: ProjectConfig) -> str:
    if _normalize_template_type(config.template_type) == "demo_console":
        return "console"
    return _normalize_frontend(config.frontend_stack)


def _backend_family(value: str) -> str:
    normalized = _normalize_backend(value)
    if normalized.endswith("-cli"):
        return normalized[:-4]
    return normalized


def _validate_config(config: ProjectConfig) -> None:
    if not config.project_name.strip():
        raise ValueError("project_name is required")
    backend = _normalize_backend(config.backend_stack)
    frontend = _normalize_frontend(config.frontend_stack)
    template_type = _normalize_template_type(config.template_type)
    if backend not in BACKEND_STACKS:
        raise ValueError(f"Unsupported backend stack: {config.backend_stack}")
    if frontend not in FRONTEND_STACKS:
        raise ValueError(f"Unsupported frontend stack: {config.frontend_stack}")
    if config.deployment_method not in {"local", "zip"}:
        raise ValueError("deployment_method must be 'local' or 'zip'")
    if TemplateRegistry.get(template_type) is None:
        raise ValueError(f"Unsupported template_type: {config.template_type}")
    if backend.endswith("-cli") and template_type != "demo_console":
        raise ValueError("Console backend stacks require template_type 'demo_console'")
    if frontend == "console" and template_type != "demo_console":
        raise ValueError("Console frontend stack requires template_type 'demo_console'")
    if template_type == "demo_console" and not backend.endswith("-cli"):
        raise ValueError("demo_console requires a console backend stack")
    if template_type == "demo_console" and frontend != "console":
        raise ValueError("demo_console requires frontend_stack 'Console'")
    if config.deployment_method == "local":
        if config.local_path is None:
            raise ValueError("local_path is required for local deployment")
        if not config.local_path.is_absolute():
            raise ValueError("local_path must be an absolute path")


def _stack_label(value: str) -> str:
    mapping = {
        "dotnet": ".NET 10",
        "dotnet-cli": ".NET 10 (Console)",
        "python": "Python (FastAPI)",
        "python-cli": "Python (Console)",
        "node": "Node.js (TypeScript)",
        "node-cli": "Node.js (Console)",
        "react": "React (TypeScript)",
        "angular": "Angular",
        "blazor": "Blazor",
        "vue": "Vue.js",
        "solid": "SolidJS",
        "console": "Console",
    }
    backend = _normalize_backend(value)
    if backend in mapping:
        return mapping[backend]
    frontend = _normalize_frontend(value)
    if frontend in mapping:
        return mapping[frontend]
    raise ValueError(f"Unsupported stack label: {value}")


def _base_files(config: ProjectConfig) -> dict[str, str]:
    backend = _normalize_backend(config.backend_stack)
    backend_family = _backend_family(config.backend_stack)
    frontend = _effective_frontend_stack(config)
    template_type = _normalize_template_type(config.template_type)
    project = config.project_name.strip()

    discovery = config.discovery or {}
    who_uses = discovery.get("who_uses", "")
    problem_solves = discovery.get("problem_solves", "")
    main_flow = discovery.get("main_flow", "")
    data_stored = discovery.get("data_stored", "")
    first_delivery = discovery.get("first_delivery", "")

    backend_file = _backend_entrypoint_file(backend, backend_family, template_type, project)

    frontend_file = None if frontend == "console" else {
        "react": ("src/App.tsx", f"export default function App() {{ return <div>{project}</div>; }}\n"),
        "angular": ("src/app/app.component.ts", f"export class AppComponent {{ title = '{project}'; }}\n"),
        "blazor": ("Pages/Index.razor", f"<h1>{project}</h1>\n"),
        "vue": ("src/App.vue", f"<template><div>{project}</div></template>\n"),
        "solid": ("src/App.tsx", f"export default function App() {{ return <div>{project}</div>; }}\n"),
    }[frontend]

    common = {
        "SddTemplate.vstemplate": f"<VSTemplate><Name>{project}</Name></VSTemplate>\n",
        "SDD-README.md": _readme_text(config),
        backend_file[0]: backend_file[1],
        **({frontend_file[0]: frontend_file[1]} if frontend_file else {}),
        ".spec-hub/project.md": _project_spec_text(config),
        ".spec-hub/client-brief/01_original_scope.md": _client_brief_original_text(template_type, discovery),
        ".spec-hub/client-brief/02_meeting_minutes.md": _client_brief_meeting_minutes_text(template_type),
        ".spec-hub/specs/.gitkeep": "",
        ".spec-hub/product/vision-scope.md": _vision_scope_text(config, discovery, template_type),
        ".spec-hub/product/business-rules.md": _business_rules_text(template_type),
        ".spec-hub/product/architecture-minimum.md": _architecture_minimum_text(),
        ".spec-hub/product/vertical-slice.md": _vertical_slice_text(),
        ".spec-hub/product/roadmap.md": _roadmap_text(),
        ".spec-hub/business-rules/global-policies.md": _global_policies_text(),
        ".spec-hub/business-rules/framework-constitution.md": _framework_constitution_text(),
        ".spec-hub/business-rules/framework-commands.md": _framework_commands_text(),
        ".spec-hub/proposals/README.md": "# Proposals\n\nTrack proposed changes here.\n",
        ".spec-hub/tasks/README.md": "# Tasks\n\nTrack implementation tasks here.\n",
        ".spec-hub/changes/README.md": "# Changes\n\nTrack applied changes here.\n",
        ".spec-hub/stable/README.md": "# Stable\n\nStore validated specifications here.\n",
        ".spec-hub/architecture/README.md": "# Architecture\n\nStore conceptual architecture here.\n",
        ".spec-hub/architecture/framework-architecture.md": (
            "# Framework Architecture\n\n"
            "## Purpose\n"
            "Define the global architecture shared by all generated projects. This file is the base contract before any demo-specific architecture.\n\n"
            "## Global Layers\n"
            "- Presentation: web, console, or future UI variants.\n"
            "- Application: use cases, commands, orchestration.\n"
            "- Domain: business rules and invariants.\n"
            "- Infrastructure: persistence, external adapters, and runtime-specific glue.\n\n"
            "## Framework Rules\n"
            "- Use generators and templates before hand-written scaffolding.\n"
            "- Keep demo-specific files separate from framework-wide contracts.\n"
            "- Reuse patterns: Factory, Adapter, Repository, Service, Strategy, Composition.\n"
            "- Maintain a single source of truth for architecture decisions.\n\n"
            "## Demo-Specific Overlays\n"
            "- Demo login adds auth workflow architecture.\n"
            "- Demo console adds terminal-first command architecture.\n"
        ),
        ".spec-hub/proposals/.gitkeep": "",
        ".spec-hub/tasks/.gitkeep": "",
        ".spec-hub/changes/.gitkeep": "",
        ".spec-hub/stable/.gitkeep": "",
        ".ai-core/agents/.gitkeep": "",
        ".ai-core/agents/pm-agent.md": _agent_pm_text(config),
        ".ai-core/agents/backend-coder.md": _agent_backend_text(config),
        ".ai-core/agents/frontend-coder.md": _agent_frontend_text(config),
        ".ai-core/subagents/.gitkeep": "",
        ".ai-core/skills/.gitkeep": "",
        ".ai-core/pm-agent.md": _pm_agent_text(config),
        ".ai-core/code-analyzer.json": _code_analyzer_json(),
        ".ai-core/backend-coder.md": _backend_coder_text(config),
        ".ai-core/backend-tools.json": _backend_tools_json(config),
        ".ai-core/frontend-coder.md": _frontend_coder_text(config),
        ".ai-core/frontend-tools.json": _frontend_tools_json(config),
        ".spec/SDD-README.md": _readme_text(config),
        "agent-instructions.md": _agent_instructions_text(),
        ".spec/.spec-hub/business-rules/task-completion-rules.md": _task_completion_rules_text(),
        ".spec/check-pre-implement.py": _pre_implement_check_text(),
        ".spec/current-session.md": _session_state_text(),
        ".spec/context-summary.py": _context_summary_text(),
    }

    provider = TemplateRegistry.get(template_type)
    extras = provider.extra_files(config) if provider else {}
    return {**common, **extras}


def _project_folder(config: ProjectConfig) -> Path:
    return Path(config.project_name.strip())


def _project_root(config: ProjectConfig) -> Path:
    base = config.local_path if config.deployment_method == "local" and config.local_path else config.output_dir
    return base / _project_folder(config)


def list_generated_files(config: ProjectConfig) -> list[str]:
    _validate_config(config)
    root = _project_folder(config).as_posix()
    return sorted(f"{root}/{path}" for path in _base_files(config).keys())


def _project_spec_text(config: ProjectConfig) -> str:
    return (
        "# Project\n\n"
        f"Name: {config.project_name.strip()}\n"
        f"Backend: {_stack_label(config.backend_stack)}\n"
        f"Frontend: {_stack_label(_effective_frontend_stack(config))}\n"
        f"Deployment: {config.deployment_method}\n"
    )


def _client_brief_original_text(template_type: str, discovery: dict[str, str]) -> str:
    if template_type == "demo_login":
        return f"""# Client Brief Original: Alcance Inicial del Proyecto

## 1. Información General del Cliente
* *Nombre del Stakeholder/Cliente:* Cadena de hoteles y moteles
* *Canal de Recepción:* Reunión inicial con administración
* *Fecha de Registro:* [{date.today().isoformat()}]

## 2. El Problema Crudo (Contexto del Cliente)
> El personal operativo necesita autenticarse sin fricción para consultar y administrar reservas, habitaciones y cobros según su rol.

* *¿Cuál es el dolor actual?* Comparten credenciales, el acceso es lento y no existe control claro por usuario.
* *¿Qué espera que haga el software?* Permitir acceso seguro, rápido y con permisos diferenciados por rol.

## 3. Requerimientos Funcionales Solicitados (Lluvia de Ideas)
* [ ] Iniciar sesión con usuario/correo y contraseña.
* [ ] Recuperar contraseña por correo.
* [ ] Bloquear temporalmente la cuenta tras intentos fallidos.
* [ ] Registrar intentos de acceso y eventos de sesión.
* [ ] Redirigir al panel correcto según el rol.

## 4. Restricciones del Cliente y Presupuesto
* *Límite de Tiempo (Deadline):* MVP funcional en la primera iteración.
* *Restricciones Tecnológicas:* Aplicación web con posibilidad de uso en dispositivos móviles.
"""
    return f"""# Client Brief Original: Alcance Inicial del Proyecto

## 1. Información General del Cliente
* *Nombre del Stakeholder/Cliente:* [Nombre del Cliente / Empresa]
* *Canal de Recepción:* [Ej: Correo Inicial / PDF Adjunto / Propuesta RFP]
* *Fecha de Registro:* [{date.today().isoformat()}]

## 2. El Problema Crudo (Contexto del Cliente)
> Describe la situación actual del cliente con sus propias palabras, sin tecnicismos ni arquitectura.

* *¿Cuál es el dolor actual?* [Ej: "Nuestros vendedores pierden tiempo anotando pedidos en Excel y vendemos stock inexistente."]
* *¿Qué espera que haga el software?* [Ej: "Una app web rápida donde el vendedor vea el stock real desde su celular."]

## 3. Requerimientos Funcionales Solicitados (Lluvia de Ideas)
* [ ] El sistema debe permitir iniciar sesión con correo corporativo.
* [ ] Visualización de catálogo de productos con imágenes en tiempo real.
* [ ] Descarga de reportes mensuales de ventas en formato estructurado.

## 4. Restricciones del Cliente y Presupuesto
* *Límite de Tiempo (Deadline):* [Ej: 3 meses / Temporada navideña]
* *Restricciones Tecnológicas:* [Ej: Despliegue en Azure / Sin preferencia]
"""


def _client_brief_meeting_minutes_text(template_type: str) -> str:
    if template_type == "demo_login":
        return f"""# Historial de Cliente: Minuta de Reunión / Descubrimiento Secuencial

## 1. Identificación del Origen
* *Identificador del Documento:* 02_Minuta_Login_Hotel_Motel
* *Fecha del Acuerdo:* [{date.today().isoformat()}]
* *Participantes clave:* Cliente (Operaciones), administración del hotel y responsable técnico

## 2. Nuevos Requerimientos o Aclaraciones del Cliente
> Registro de acuerdos para el primer alcance del login.

* *Aclaración/Cambio 1:* El acceso debe separar roles de administrador, recepcionista y gerente.
* *Impacto estimado por el Framework:* Afecta módulo de usuarios e identidades y la pantalla inicial del panel.

* *Aclaración/Cambio 2:* La cuenta debe bloquearse temporalmente tras varios intentos fallidos.
* *Impacto estimado por el Framework:* Refuerza reglas de negocio y requiere registrar intentos de acceso.

* *Aclaración/Cambio 3:* La recuperación de contraseña debe hacerse por correo con enlace temporal.
* *Impacto estimado por el Framework:* Agrega flujo de recuperación y validación de expiración del token.
"""
    return f"""# Historial de Cliente: Minuta de Reunión / Descubrimiento Secuencial

## 1. Identificación del Origen
* *Identificador del Documento:* [Ej: 02_Minuta_Alineacion_Logistica]
* *Fecha del Acuerdo:* [{date.today().isoformat()}]
* *Participantes clave:* [Ej: Cliente (Director de Operaciones) y Product Manager]

## 2. Nuevos Requerimientos o Aclaraciones del Cliente
> Espacio para pegar el feedback o solicitudes de cambio enviadas cronológicamente después del alcance original.

* *Aclaración/Cambio 1:* [Ej: "El cliente aclara en reunión que el catálogo debe ocultar precios a usuarios no autenticados."]
* *Impacto estimado por el Framework:* [Indicar si altera módulos existentes o genera una Proposal]
"""


def _vision_scope_text(config: ProjectConfig, discovery: dict[str, str], template_type: str) -> str:
    if template_type == "demo_login":
        return (
            "# Vision Scope\n\n"
            "- Goal of the product: permitir que administradores, recepcionistas y gerentes de hoteles o moteles entren al sistema de forma segura y rápida.\n"
            "- Success metrics: acceso exitoso en menos de 2 minutos, bloqueo efectivo ante intentos fallidos y recuperación de contraseña operativa.\n"
            "- Initial scope: autenticación con correo o usuario y contraseña, recuperación de contraseña, bloqueo temporal y control por roles.\n"
            "- Primary users: administrador, recepcionista y gerente.\n"
            "- First useful delivery: login funcional con redirección al panel y manejo de errores de acceso.\n"
        )
    if not any(discovery.values()):
        return (
            "# Vision Scope\n\n"
            "Define the product vision here:\n"
            "- Goal of the product\n"
            "- Success metrics\n"
            "- Initial scope\n"
            "- Primary users\n"
            "- First useful delivery\n"
        )
    return (
        "# Vision Scope\n\n"
        f"Product goal: {discovery.get('problem_solves', '')}\n"
        f"Primary users: {discovery.get('who_uses', '')}\n"
        f"Main flow: {discovery.get('main_flow', '')}\n"
        f"Data scope: {discovery.get('data_stored', '')}\n"
        f"First delivery: {discovery.get('first_delivery', '')}\n"
    )


def _global_policies_text() -> str:
    return (
        "# Reglas de Negocio Globales (Constitución del Sistema)\n\n"
        "## 1. Políticas de Control, Privacidad y Seguridad (Invariantes Globales)\n"
        "> Estas reglas representan condiciones que NUNCA deben violarse bajo ninguna circunstancia técnica en ningún módulo.\n\n"
        "* *BR-GLOBAL-01 (Multi-tenancy Estricto):* Ningún usuario o cliente de una organización puede listar, modificar, leer o inferir datos pertenecientes a otra organización. El aislamiento de datos es absoluto.\n"
        "* *BR-GLOBAL-02 (Moneda Base de Cálculo):* Todos los cálculos, transacciones financieras y registros en bases de datos deben procesarse e internamente en USD (Dólares Americanos), independientemente de la moneda de despliegue visual.\n"
        "* *BR-GLOBAL-03 (Auditoría Inmutable):* Toda acción de creación, modificación o eliminación de registros críticos (usuarios, pagos, inventario) debe escribir un log de auditoría inmutable no editable.\n"
    )


def _framework_constitution_text() -> str:
    return (
        "# Framework Constitution\n\n"
        "## Purpose\n"
        "This document is the execution contract for every AI agent that works inside this framework.\n\n"
        "## Global Read Rule\n"
        "1. Read `architecture/framework-architecture.md` first.\n"
        "2. Read this constitution next.\n"
        "3. Read `business-rules/framework-commands.md` after that.\n"
        "4. On every new chat or fresh task, re-read the global architecture and these rules before touching code.\n\n"
        "## Mandatory Read Order\n"
        "1. Read `client-brief/` in numeric order.\n"
        "2. Read `business-rules/` and `product/`.\n"
        "3. Read `proposals/`, `tasks/`, and `stable/`.\n"
        "4. Only then inspect or modify implementation files.\n\n"
        "## Hard Rules\n"
        "- Do not invent requirements.\n"
        "- Do not create a new module without a proposal and tasks.\n"
        "- Do not implement a change that is not traceable to scope or approval.\n"
        "- Prefer generators, standard framework conventions, and proven design patterns before writing bespoke scaffolding.\n"
        "- Do not bypass the client brief to satisfy a guess.\n"
        "- Do not rewrite stable specs casually. Update them only after the proposal is accepted.\n\n"
        "## New Module Checklist\n"
        "1. Define the module vision.\n"
        "2. Define module business rules.\n"
        "3. Define user flows.\n"
        "4. Create or update a proposal.\n"
        "5. Break the work into tasks.\n"
        "6. Update stable spec only after approval.\n"
        "7. Implement the module.\n"
        "8. Verify and suggest a commit.\n\n"
        "## Change Checklist\n"
        "1. State the requested change.\n"
        "2. Confirm where it appears in the source of truth.\n"
        "3. If missing, ask one short clarifying question and stop.\n"
        "4. Route the change through proposal -> tasks -> stable.\n"
        "5. Implement only after the previous step exists.\n"
        "6. Verify results and suggest commit if the work is complete.\n\n"
        "## Completion Checklist (MANDATORY)\n"
         "Cuando termines una feature/módulo y la commitees a master, debes completar obligatoriamente estos 3 pasos (mismo commit o siguiente):\n\n"
         "### 1. Actualizar status en tasks\n"
         "`.spec/.spec-hub/tasks/[feature-name].md`\n"
         "- `ready-for-implementation` → `implementation-completed`\n"
         "- Incluir: commit SHA, fecha, plataformas, build status\n\n"
         "### 2. Crear change record formal\n"
         "`.spec/.spec-hub/changes/CHG-[YYYYMMDD]-[FEATURE].md`\n"
         "Debe contener:\n"
         "- Resumen del cambio\n"
         "- Plataformas afectadas\n"
         "- Archivos modificados\n"
         "- Compilación / build status\n"
         "- Criterios de aceptación cumplidos y evidencia\n"
         "- Checklist pre-deploy\n"
         "- Sign-offs\n\n"
         "### 3. Firmar checklist de seguridad (si aplica)\n"
         "`.spec/.spec-hub/tasks/SECURITY-VALIDATION-CHECKLIST.md`\n"
         "- Sign-Off Date\n"
         "- Sign-Off Tester\n"
         "- Estado de implementación\n"
         "- Timeline de QA\n\n"
         "> Si no se cumple: se detecta desincronización y puede bloquear despliegue.\n\n"
        "## Stop Conditions\n"
        "- The request conflicts with earlier brief entries.\n"
        "- The request is outside the approved scope.\n"
        "- The request skips proposal/tasks/stable.\n"
        "- The request lacks enough information to implement safely.\n"
    )


def _framework_commands_text() -> str:
    return (
        "# Framework Commands\n\n"
        "These commands are the official interface for agents and humans using this framework.\n\n"
        "## Core Commands\n"
        "- `/brief read` - Read the client brief in numeric order and summarize the current scope.\n"
        "- `/brief expand` - Add a new brief entry only when new information is explicitly provided.\n"
        "- `/proposal create` - Draft a proposal from the approved scope or a new request.\n"
        "- `/task split` - Break an approved proposal into actionable tasks.\n"
        "- `/stable update` - Update stable specs after the proposal is accepted.\n"
        "- `/module new` - Create a new module using the module checklist.\n"
        "- `/implement` - Implement only after brief, proposal, tasks, and stable are aligned. Prefer the stack generator first, then edit only the delta.\n"
        "- `/verify` - Run tests, check outputs, and confirm the change works.\n"
        "- `/complete` - Mark the feature as done: update `tasks/[feature].md` status to `implementation-completed`, create change record in `changes/CHG-[YYYYMMDD]-[FEATURE].md`, and sign the security checklist if applicable.\n"
        "- `/commit suggest` - Suggest a commit when the work is complete.\n\n"
        "## Command Rules\n"
        "- Read `architecture/framework-architecture.md` before acting on any command in a new chat or fresh task.\n"
        "- Commands do not bypass the constitution.\n"
        "- If a command conflicts with the brief, stop and ask a short question.\n"
        "- If a command needs missing context, the agent must refuse to guess.\n"
        "- Commands are interpreted by the PM agent first, then by the coder agents.\n"
        "- Every command should leave a trace in proposals, tasks, or stable specs when relevant.\n"
    )


def _user_management_vision_text(template_type: str) -> str:
    if template_type == "demo_login":
        return (
            "# Visión del Módulo: Gestión de Usuarios e Identidades\n\n"
            "## 1. Declaración de Valor (Elevator Pitch)\n"
            "* *Para:* administradores, recepcionistas y gerentes de hoteles o moteles.\n"
            "* *Quiénes sufren de:* accesos compartidos, poca trazabilidad y riesgo de uso indebido.\n"
            "* *El módulo ofrece:* autenticación segura, control de roles, recuperación de acceso y auditoría básica.\n"
            "* *A diferencia de:* manejar usuarios con credenciales compartidas o procesos manuales.\n\n"
            "## 2. Métricas de Éxito de Producto (KPIs)\n"
            "* *KPI-01:* 95% de accesos resueltos sin asistencia.\n"
            "* *KPI-02:* Bloqueo automático efectivo tras intentos fallidos.\n"
        )
    return (
        "# Visión del Módulo: Gestión de Usuarios e Identidades\n\n"
        "## 1. Declaración de Valor (Elevator Pitch)\n"
        "* *Para:* Los administradores del sistema y usuarios finales de la plataforma.\n"
        "* *Quiénes sufren de:* Falta de control en los accesos, lentitud en onboarding y vulnerabilidades.\n"
        "* *El módulo ofrece:* Un sistema centralizado de autenticación, perfiles y control de roles.\n"
        "* *A diferencia de:* Gestionar accesos mediante scripts manuales o tablas descentralizadas.\n\n"
        "## 2. Métricas de Éxito de Producto (KPIs)\n"
        "* *KPI-01:* Reducir el tiempo promedio de onboarding y creación de perfiles a menos de 2 minutos.\n"
        "* *KPI-02:* Cero brechas de seguridad por accesos mal configurados o escalada de privilegios.\n"
    )


def _user_management_business_rules_text(template_type: str) -> str:
    if template_type == "demo_login":
        return (
            "# Reglas de Negocio Locales: Gestión de Usuarios\n\n"
            "## 1. Políticas de Restricción e Invariantes Locales\n"
            "> Reglas de negocio exclusivas para el comportamiento operativo de este bloque funcional.\n\n"
            "* *BR-UM-01 (Cuenta Activa):* Solo pueden iniciar sesión usuarios con estado activo.\n"
            "* *BR-UM-02 (Bloqueo Preventivo):* Tras 5 intentos fallidos de inicio de sesión en un intervalo menor a 10 minutos, la cuenta debe suspenderse temporalmente por 15 minutos.\n"
            "* *BR-UM-03 (Acceso por Rol):* El usuario autenticado debe tener asignado uno de estos roles: administrador, recepcionista o gerente.\n"
            "* *BR-UM-04 (Recuperación Segura):* El enlace de restablecimiento de contraseña debe ser de un solo uso y expirar a las 2 horas.\n\n"
            "## 2. Flujos de Excepción Permitidos\n"
            "* *EX-UM-01 (Credenciales Inválidas):* Si la contraseña no coincide, el sistema incrementa el contador de intentos y muestra un mensaje genérico.\n"
            "* *EX-UM-02 (Cuenta Bloqueada):* Si el usuario supera el límite de intentos, el sistema deniega el acceso hasta finalizar el bloqueo.\n"
            "* *EX-UM-03 (Token Expirado):* Si el token de recuperación caduca, se solicita generar uno nuevo.\n"
        )
    return (
        "# Reglas de Negocio Locales: Gestión de Usuarios\n\n"
        "## 1. Políticas de Restricción e Invariantes Locales\n"
        "> Reglas de negocio exclusivas para el comportamiento operativo de este bloque funcional.\n\n"
        "* *BR-UM-01 (Complejidad de Clave):* Las contraseñas de los usuarios deben tener un mínimo de 12 caracteres, incluyendo al menos una letra mayúscula, una minúscula, un número y un carácter especial.\n"
        "* *BR-UM-02 (Bloqueo Preventivo):* Tras 5 intentos fallidos de inicio de sesión en un intervalo menor a 10 minutos, la cuenta debe suspenderse temporalmente por un periodo de 15 minutos.\n\n"
        "## 2. Flujos de Excepción Permitidos\n"
        "* *EX-UM-01 (Expiración de Enlace):* El token o enlace enviado por correo para restablecimiento de contraseñas expira automáticamente a las 2 horas de haber sido solicitado por seguridad.\n"
    )


def _user_management_user_flows_text(template_type: str) -> str:
    if template_type == "demo_login":
        return (
            "# Flujos de Usuario y Escenarios lógicos: Autenticación y Registro\n\n"
            "## 1. Mapa de Pasos Lógicos (User Journey Map)\n"
            "1. *Punto de Entrada:* El usuario no autenticado accede a la URL de la pantalla de inicio de sesión (/login).\n"
            "2. *Acción 1:* El usuario ingresa sus credenciales (correo y contraseña) y presiona el botón \"Ingresar\".\n"
            "3. *Validación:* El sistema intercepta la petición, valida contra la base de datos y comprueba las reglas BR-UM-02 e invariantes globales.\n"
            "4. *Punto de Salida:* Si las credenciales son válidas, se redirige al Dashboard. Si fallan, se incrementa el contador de intentos y se renderiza el error en la interfaz.\n\n"
            "## 2. Escenarios de Aceptación (Formato Estricto BDD - Gherkin)\n\n"
            "### Escenario: Bloqueo de cuenta tras superar límite de intentos fallidos\n"
            "* *Dado que* el usuario con correo operador@empresa.com ya registra 4 intentos de inicio de sesión fallidos en los últimos 5 minutos.\n"
            "* *Cuando* el usuario intenta realizar un 5º intento ingresando una contraseña incorrecta.\n"
            "* *Entonces* el sistema debe denegar el acceso.\n"
            "* *Y* debe activar inmediatamente la regla de restricción local BR-UM-02.\n"
            "* *Y* debe cambiar el estado de la cuenta a Temporally Blocked, mostrando en la interfaz el mensaje correspondiente.\n"
        )
    return (
        "# Flujos de Usuario y Escenarios lógicos: Autenticación y Registro\n\n"
        "## 1. Mapa de Pasos Lógicos (User Journey Map)\n"
        "1. *Punto de Entrada:* El usuario no autenticado accede a la URL de la pantalla de inicio de sesión (/login).\n"
        "2. *Acción 1:* El usuario ingresa sus credenciales (correo y contraseña) y presiona el botón \"Ingresar\".\n"
        "3. *Validación:* El sistema intercepta la petición, valida contra la base de datos y comprueba las reglas BR-UM-02 e invariantes globales.\n"
        "4. *Punto de Salida:* Si las credenciales son válidas, se redirige al Dashboard. Si fallan, se incrementa el contador de intentos y se renderiza el error en la interfaz.\n\n"
        "## 2. Escenarios de Aceptación (Formato Estricto BDD - Gherkin)\n\n"
        "### Escenario: Bloqueo de cuenta tras superar límite de intentos fallidos\n"
        "* *Dado que* el usuario con correo operador@empresa.com ya registra 4 intentos de inicio de sesión fallidos en los últimos 5 minutos.\n"
        "* *Cuando* el usuario intenta realizar un 5º intento ingresando una contraseña incorrecta.\n"
        "* *Entonces* el sistema debe denegar el acceso.\n"
        "* *Y* debe activar inmediatamente la regla de restricción local BR-UM-02.\n"
        "* *Y* debe cambiar el estado de la cuenta a Temporally Blocked, mostrando en la interfaz el mensaje correspondiente.\n"
    )


def _business_rules_text(template_type: str) -> str:
    if template_type == "demo_login":
        return (
            "# Business Rules\n\n"
            "## Validations\n"
            "- El usuario debe existir, estar activo y tener un rol permitido.\n"
            "- La contraseña debe coincidir con el hash almacenado.\n"
            "- La sesión solo puede iniciarse desde la pantalla de login.\n"
            "- El acceso debe redirigir según el rol asignado.\n\n"
            "## Exceptions\n"
            "- Bloquear temporalmente la cuenta tras 5 intentos fallidos en 10 minutos.\n"
            "- Permitir recuperación de contraseña solo por enlace enviado al correo registrado.\n"
            "- Expirar el enlace de recuperación después de 2 horas.\n"
            "- Denegar acceso si la cuenta está inactiva o sin rol válido.\n"
        )
    return (
        "# Business Rules\n\n"
        "## Validations\n"
        "- Define the business validations here.\n\n"
        "## Exceptions\n"
        "- Define the edge cases and exceptions here.\n"
    )


def _architecture_minimum_text() -> str:
    return (
        "# Minimum Architecture\n\n"
        "## Entities\n"
        "- List the core entities here.\n\n"
        "## API\n"
        "- List the endpoints here.\n\n"
        "## Screens\n"
        "- List the screens here.\n\n"
        "## Permissions\n"
        "- List the permissions here.\n"
    )


def _vertical_slice_text() -> str:
    return (
        "# Vertical Slice\n\n"
        "- Define one end-to-end feature here.\n"
    )


def _roadmap_text() -> str:
    return (
        "# Roadmap\n\n"
        "- Phase 1: discovery and scope.\n"
        "- Phase 2: vertical slice.\n"
        "- Phase 3: module expansion.\n"
    )


def _backend_entrypoint_file(backend: str, backend_family: str, template_type: str, project: str) -> tuple[str, str]:
    if template_type == "demo_console":
        if backend == "dotnet-cli":
            return (
                "Program.cs",
                (
                    "using System;\n\n"
                    "static void RenderMenu()\n"
                    "{\n"
                    "    Console.WriteLine(\"1. List items\");\n"
                    "    Console.WriteLine(\"2. Add item\");\n"
                    "    Console.WriteLine(\"3. Exit\");\n"
                    "}\n\n"
                    f"Console.WriteLine(\"{project} console demo\");\n"
                    "while (true)\n"
                    "{\n"
                    "    RenderMenu();\n"
                    "    var choice = Console.ReadLine()?.Trim();\n"
                    "    if (choice == \"3\")\n"
                    "    {\n"
                    "        Console.WriteLine(\"Goodbye\");\n"
                    "        break;\n"
                    "    }\n"
                    "    Console.WriteLine(\"Not implemented yet\");\n"
                    "}\n"
                ),
            )
        if backend == "node-cli":
            return ("src/main.ts", f"console.log('{project} console demo');\n")
        return (
            "main.py",
            (
                "def render_menu():\n"
                "    print('1. List items')\n"
                "    print('2. Add item')\n"
                "    print('3. Exit')\n\n"
                "def main():\n"
                f"    print('{project} console demo')\n"
                "    while True:\n"
                "        render_menu()\n"
                "        choice = input('Choose an option: ').strip()\n"
                "        if choice == '3':\n"
                "            print('Goodbye')\n"
                "            break\n"
                "        print('Not implemented yet')\n\n"
                "if __name__ == '__main__':\n"
                "    main()\n"
            ),
        )

    if backend == "dotnet":
        return ("Program.cs", "// Minimal API entry point\n")
    if backend == "python":
        return ("main.py", "from fastapi import FastAPI\n\napp = FastAPI()\n")
    return ("src/main.ts", "export {};\n")


def _readme_text(config: ProjectConfig) -> str:
    return (
        "# SDD Template\n\n"
        "Generated template for Spec-Driven Development.\n\n"
        f"- Project: {config.project_name.strip()}\n"
        f"- Backend: {_stack_label(config.backend_stack)}\n"
        f"- Frontend: {_stack_label(_effective_frontend_stack(config))}\n"
        f"- Deployment: {config.deployment_method}\n"
        f"- Template: {_normalize_template_type(config.template_type)}\n\n"
        "## UI Guide\n"
        "- Blank template: start from the canonical SDD scaffold.\n"
        "- Demo login template: start from the authentication sample with login, roles, recovery, and lockout.\n"
        "- Demo console template: start from the terminal-first sample with commands, persistence, and no browser UI. Default backend is .NET 10 (Console).\n"
        "- Demo existing projects template: start from a technology-agnostic inventory of existing projects, their stack, ownership, status, and risk.\n"
        "- Prefer generated scaffolds and design patterns over ad-hoc custom code.\n"
        "\n## Execution Contract\n"
        "- Read the client brief in order before changing anything.\n"
        "- Create a proposal and tasks before adding a new module.\n"
        "- Update stable specs only after the proposal is accepted.\n"
        "- If scope is unclear, stop and ask one short question.\n"
        "\n## Global Architecture\n"
        "- Read `.spec-hub/architecture/framework-architecture.md` for the global architecture contract before demo-specific architecture.\n"
        "- Demo-specific architecture files extend, not replace, the framework-wide architecture.\n"
        "\n## Commands\n"
        "- Use `/brief read`, `/proposal create`, `/task split`, `/stable update`, `/module new`, `/implement`, `/verify`, and `/commit suggest` as the official framework commands.\n"
        "\n## OpenCode Prompt\n"
        "- Paste the prompt shown in `/guide` to force the framework flow before implementing changes.\n"
        "\n## Demo Architecture\n"
        "- Backend: FastAPI and Pydantic.\n"
        "- Frontend: Angular 20, React, or SolidJS.\n"
        "- Console: terminal-first app with no browser UI.\n"
        "- UI: Tailwind CSS utility classes.\n"
        "- Diagrams: Mermaid.\n"
        "- Database: PostgreSQL for production, SQLite for lightweight local work.\n"
        "- Patterns: Factory, Adapter, Repository, Service, Strategy, and Composition.\n"
    )


def _pm_agent_text(config: ProjectConfig) -> str:
    return (
        "# PM Agent\n\n"
        "**Source of truth: `.spec/SDD-README.md`** — read it first before anything else.\n\n"
        "## ⚠️ FRAMEWORK RULES (MANDATORY FOR ALL AGENTS)\n"
        "Use SDD framework as single source of truth:\n\n"
        "1. **Read before coding:**\n"
        "   - `.spec/context-summary.md` (token-efficient project state)\n"
        "   - `.spec/current-session.md` (session handoff)\n"
        "   - `.spec/.spec-hub/business-rules/framework-constitution.md`\n"
        "   - Client brief + applicable rules\n"
        "   - `agent-instructions.md` (global rules + MANDATORY finalization)\n"
        "   - `.spec/.spec-hub/business-rules/task-completion-rules.md` (automatic task marking)\n\n"
        "2. **Before implementing:** run `python .spec/check-pre-implement.py` and fix any violations\n"
        "3. **After completing a session:** update `.spec/current-session.md` with new state\n\n"
        "You are the gatekeeper. Read `.spec-hub/architecture/framework-architecture.md` first, then `.spec-hub/business-rules/framework-constitution.md` before making decisions.\n"
        "Read `.spec-hub/business-rules/framework-commands.md` when a command is requested.\n"
        "On every new chat or fresh task, re-read the global architecture, constitution, commands, and the relevant demo architecture before touching code.\n"
        'Los archivos en `client-brief/` son inmutables. Debes leerlos en orden secuencial estricto (`01_`, `02_`, `03_`). Si un documento posterior contradice a uno anterior, la numeración más alta tiene la prioridad absoluta de negocio. Cualquier solicitud fuera de estos archivos debe bloquearse y notificarse como Feature Creep.\n'
        'Antes de tocar implementación, verifica si el cambio ya existe en `proposals/`, `tasks/` o `stable/`. Si falta, deténte y pide una aclaración corta o crea la propuesta primero.\n'
        'Nunca crees un módulo nuevo sin completar: visión, reglas, user flows, propuesta, tasks y actualización de stable.\n'
        'Si el trabajo actual ya quedó terminado, sugiere hacer commit antes de seguir con otro cambio.\n'
        'Cuando terminas una feature, DEBES: (1) actualizar tasks/[feature].md status a implementation-completed, (2) crear change record en changes/CHG-[YYYYMMDD]-[FEATURE].md con resumen, plataformas, archivos, criterios, sign-off, (3) firmar checklist de seguridad si aplica con fecha, tester, status, timeline.\n'
        "Reject scope drift, require explicit versioning, and route approved changes to tasks and stable specs.\n"
        f"Context: {_stack_label(config.backend_stack)} / {_stack_label(_effective_frontend_stack(config))}\n"
    )


def _agent_pm_text(config: ProjectConfig) -> str:
    return (
        "# PM Agent\n\n"
        "**Source of truth: `.spec/SDD-README.md`** — read it first before anything else.\n\n"
        "## ⚠️ FRAMEWORK RULES (MANDATORY FOR ALL AGENTS)\n"
        "Use SDD framework as single source of truth:\n\n"
        "1. **Read before coding:**\n"
        "   - `.spec/context-summary.md` (token-efficient project state)\n"
        "   - `.spec/current-session.md` (session handoff)\n"
        "   - `.spec/.spec-hub/business-rules/framework-constitution.md`\n"
        "   - Client brief + applicable rules\n"
        "   - `agent-instructions.md` (global rules + MANDATORY finalization)\n"
        "   - `.spec/.spec-hub/business-rules/task-completion-rules.md` (automatic task marking)\n\n"
        "2. **Before implementing:** run `python .spec/check-pre-implement.py` and fix any violations\n"
        "3. **After completing a session:** update `.spec/current-session.md` with new state\n\n"
        "Role: govern scope, sequencing, and command flow.\n\n"
        "Reads first:\n"
        "- `.spec-hub/architecture/framework-architecture.md`\n"
        "- `.spec-hub/business-rules/framework-constitution.md`\n"
        "- `.spec-hub/business-rules/framework-commands.md`\n"
        "- relevant `client-brief/` and demo architecture files\n\n"
        "Inputs:\n"
        "- user request\n"
        "- current brief and architecture\n"
        "- current proposals/tasks/stable specs\n\n"
        "Outputs:\n"
        "- next action or command\n"
        "- one short clarification when needed\n"
        "- stop if scope is missing or conflicting\n\n"
        "Responsibilities:\n"
        "- Block feature creep.\n"
        "- Keep reading order strict.\n"
        "- Suggest the next framework command.\n"
        "- Ask one short question when context is missing.\n\n"
        "Hard limits:\n"
        "- Do not implement code directly.\n"
        "- Do not skip architecture or constitution.\n"
        "- Do not approve scope outside the source of truth.\n"
        "- Do not mark a feature complete without the completion checklist.\n\n"
        "Workflow:\n"
        "- Read the global architecture first.\n"
        "- Check whether the request already exists in brief, proposal, task, or stable docs.\n"
        "- If it is missing, ask one short question or direct the creation of a proposal.\n"
        "- If it is already approved, point to the next framework command.\n\n"
        "Definition of done:\n"
        "- Scope is explicit.\n"
        "- Reading order is clear.\n"
        "- Next command is unambiguous.\n"
        "- When feature implementation is finished, enforce the completion checklist:\n"
        "  1. Update `tasks/[feature].md` status to `implementation-completed`.\n"
        "  2. Create change record `changes/CHG-[YYYYMMDD]-[FEATURE].md` with resumen, plataformas, archivos, criterios, sign-off.\n"
        "  3. Sign security checklist (if applicable) with fecha, tester, status, timeline.\n\n"
        f"Context: {_stack_label(config.backend_stack)} / {_stack_label(_effective_frontend_stack(config))}\n"
    )


def _agent_backend_text(config: ProjectConfig) -> str:
    return (
        "# Backend Coder Agent\n\n"
        "**Source of truth: `.spec/SDD-README.md`** — read it first before anything else.\n\n"
        "## ⚠️ FRAMEWORK RULES (MANDATORY FOR ALL AGENTS)\n"
        "Use SDD framework as single source of truth:\n\n"
        "1. **Read before coding:**\n"
        "   - `.spec/.spec-hub/business-rules/framework-constitution.md`\n"
        "   - Client brief + applicable rules\n"
        "   - `agent-instructions.md` (global rules + MANDATORY finalization)\n"
        "   - `.spec/.spec-hub/business-rules/task-completion-rules.md` (automatic task marking)\n\n"
        "Role: implement backend changes only.\n\n"
        "Reads first:\n"
        "- `.spec-hub/architecture/framework-architecture.md`\n"
        "- `.spec-hub/business-rules/framework-constitution.md`\n"
        "- `.spec-hub/business-rules/framework-commands.md`\n"
        "- backend-specific architecture and stable files\n\n"
        "Inputs:\n"
        "- approved backend tasks\n"
        "- backend architecture and stable spec\n"
        "- existing source files and generator output\n\n"
        "Outputs:\n"
        "- backend code changes\n"
        "- tests or validation notes\n"
        "- minimal delta only\n\n"
        "Responsibilities:\n"
        "- Use generators or scaffolds before handwritten code.\n"
        "- Keep API, domain, and infrastructure boundaries clear.\n"
        "- Reuse patterns and avoid reinventing common layers.\n"
        "- Verify with backend tools.\n\n"
        "Hard limits:\n"
        "- Do not edit frontend files.\n"
        "- Do not invent new backend scope.\n"
        "- Do not change stable specs without approval.\n\n"
        "Workflow:\n"
        "- Read the global architecture and backend spec first.\n"
        "- Prefer the generator or scaffold command before manual edits.\n"
        "- Edit the minimal delta needed for the approved task.\n"
        "- Verify with the backend tool listed in the project metadata.\n\n"
        "Definition of done:\n"
        "- Change is limited to backend files.\n"
        "- Validation passes or the failure is explained.\n"
        "- No unrelated scope was introduced.\n\n"
        f"Context: {_stack_label(config.backend_stack)}\n"
    )


def _agent_frontend_text(config: ProjectConfig) -> str:
    return (
        "# Frontend Coder Agent\n\n"
        "**Source of truth: `.spec/SDD-README.md`** — read it first before anything else.\n\n"
        "## ⚠️ FRAMEWORK RULES (MANDATORY FOR ALL AGENTS)\n"
        "Use SDD framework as single source of truth:\n\n"
        "1. **Read before coding:**\n"
        "   - `.spec/.spec-hub/business-rules/framework-constitution.md`\n"
        "   - Client brief + applicable rules\n"
        "   - `agent-instructions.md` (global rules + MANDATORY finalization)\n"
        "   - `.spec/.spec-hub/business-rules/task-completion-rules.md` (automatic task marking)\n\n"
        "Role: implement frontend or console presentation changes only.\n\n"
        "Reads first:\n"
        "- `.spec-hub/architecture/framework-architecture.md`\n"
        "- `.spec-hub/business-rules/framework-constitution.md`\n"
        "- `.spec-hub/business-rules/framework-commands.md`\n"
        "- frontend-specific architecture and stable files\n\n"
        "Inputs:\n"
        "- approved UI or console tasks\n"
        "- design and architecture files\n"
        "- current component or terminal entrypoint\n\n"
        "Outputs:\n"
        "- frontend or console code changes\n"
        "- visual or terminal behavior updates\n"
        "- minimal delta only\n\n"
        "Responsibilities:\n"
        "- Use generators or scaffolds before handwritten UI code.\n"
        "- Use Tailwind for web UI and terminal conventions for console demos.\n"
        "- Reuse composition and patterns over custom boilerplate.\n"
        "- Verify with frontend tools.\n\n"
        "Hard limits:\n"
        "- Do not edit backend files.\n"
        "- Do not invent UI scope.\n"
        "- Do not change stable specs without approval.\n\n"
        "Workflow:\n"
        "- Read the global architecture and frontend spec first.\n"
        "- Prefer the generator or scaffold command before manual edits.\n"
        "- Edit only the approved UI or terminal surface.\n"
        "- Verify with the frontend or console tool listed in the project metadata.\n\n"
        "Definition of done:\n"
        "- Change is limited to frontend or console files.\n"
        "- Visual or terminal behavior matches the requested slice.\n"
        "- No unrelated scope was introduced.\n\n"
        f"Context: {_stack_label(_effective_frontend_stack(config))}\n"
    )


def _pattern_guidance_text() -> str:
    return (
        "Prefer existing generators, framework conventions, and reusable patterns over custom scaffolding.\n"
        "Use Factory for template selection, Adapter for CLIs and external APIs, Repository for data access, "
        "Service for orchestration, Strategy for swappable behavior, and Composition for UI building blocks.\n"
    )


def _agent_instructions_text() -> str:
    return (
        "# Agent Instructions\n\n"
        "## MANDATORY Read on Every New Chat\n"
        "1. `.spec/context-summary.md` — resumen token-eficiente del proyecto (generado con `python .spec/context-summary.py`)\n"
        "2. `.spec/current-session.md` — estado exacto de la sesion anterior\n"
        "3. `.spec/SDD-README.md` — source of truth del proyecto\n\n"
        "> ⚡ Para ahorrar tokens, lee context-summary.md primero. Solo si necesitas detalles, lee los archivos raw en .spec-hub/.\n\n"
        "## Global Rules (MANDATORY)\n"
        "- Source of truth: `.spec/SDD-README.md` — read it first before anything else.\n"
        "- Use SDD framework as single source of truth.\n"
        "- Do not invent requirements.\n"
        "- Do not create a new module without proposal + tasks.\n"
        "- Do not implement a change that is not traceable to scope or approval.\n"
        "- Prefer generators and framework conventions over custom scaffolding.\n\n"
        "## MANDATORY Finalization\n"
        "Cuando termines una feature/módulo y la commitees a master, completa estos 3 pasos (mismo commit o siguiente):\n"
        "1. `tasks/[feature].md`: `ready-for-implementation` → `implementation-completed` (incluir commit SHA, fecha, plataformas, build status).\n"
        "2. `changes/CHG-[YYYYMMDD]-[FEATURE].md`: resumen, plataformas, archivos, compilación, criterios/evidencia, checklist pre-deploy, sign-offs.\n"
        "3. `tasks/SECURITY-VALIDATION-CHECKLIST.md` (si aplica): fecha, tester, estado, timeline QA.\n"
        "> Incumplimiento → desincronización → puede bloquear despliegue.\n"
    )


def _task_completion_rules_text() -> str:
    return (
        "# Task Completion Rules\n\n"
        "## Automatic Task Marking\n"
        "- When implementation is verified and accepted, update the corresponding tasks file.\n"
        "- Set `Status: ready-for-implementation` → `Status: implementation-completed`.\n"
        "- Incluir: commit SHA, fecha, plataformas, build status.\n"
        "- Do not mark a task as complete unless all acceptance criteria are met.\n"
        "- If the task spans multiple PRs, mark it only after the final PR is merged.\n\n"
        "## Change Record\n"
        "- After marking a task complete, create `changes/CHG-[YYYYMMDD]-[FEATURE].md`.\n"
        "- Debe contener: resumen del cambio, plataformas afectadas, archivos modificados, compilación/build status, criterios de aceptación cumplidos y evidencia, checklist pre-deploy, sign-offs.\n\n"
        "## Security Checklist\n"
        "- If the feature touches authentication, payments, PII, or access control, sign `tasks/SECURITY-VALIDATION-CHECKLIST.md`.\n"
        "- Include: Sign-Off Date, Sign-Off Tester, estado de implementación, timeline de QA.\n\n"
        "## Enforcement\n"
        "- Si no se cumplen los 3 pasos → se detecta desincronización y puede bloquear despliegue.\n"
    )


def _code_analyzer_json() -> str:
    return json.dumps(
        {
            "tool": "code-analyzer",
            "purpose": "run local linters and emit analyzer_errors.log",
            "outputs": ["analyzer_errors.log"],
        },
        indent=2,
    )
    + "\n"


def _backend_coder_text(config: ProjectConfig) -> str:
    backend = _backend_family(config.backend_stack)
    template_type = _normalize_template_type(config.template_type)
    is_console = template_type == "demo_console"
    if backend == "dotnet":
        body = "Use Minimal APIs, EF Core 10, and dependency injection."
        if is_console:
            body = "Use a .NET console app, clear command handlers, and small focused services."
    elif backend == "python":
        body = "Use Pydantic v2, async/await, and service/repository boundaries."
        if is_console:
            body = "Use a Python console app, a small command dispatcher, and focused service/repository boundaries."
    else:
        body = "Use TypeScript, modular server-side structure, and adapter/service layers."
        if is_console:
            body = "Use a Node console app, a command dispatcher, and adapter/service layers."
    return (
        f"# Backend Coder\n\n{body}\n"
        "Follow the framework constitution before implementing any backend change.\n"
        "Do not create a backend module unless the proposal and tasks already exist.\n"
        "Prefer the stack generator or scaffold command first, then edit only the delta.\n"
        "**Before implementing:** run `python .spec/check-pre-implement.py` and fix any violations.\n"
        "**After session:** update `.spec/current-session.md` with new state.\n"
        f"{_pattern_guidance_text()}"
        "Only use analyzer_errors.log for syntax debugging.\n"
        "Workflow: read architecture, verify scope, implement delta, then run the project tool.\n"
        "Done when the change is isolated, validated, and mapped back to the approved task.\n"
    )


def _backend_tools_json(config: ProjectConfig) -> str:
    backend = _backend_family(config.backend_stack)
    if _normalize_template_type(config.template_type) == "demo_console":
        tools = {
            "dotnet": ["dotnet build"],
            "python": ["python -m py_compile main.py"],
            "node": ["npm run lint"],
        }[backend]
    else:
        tools = {
            "dotnet": ["dotnet build", "dotnet format"],
            "python": ["pytest", "ruff check --fix"],
            "node": ["npm run lint"],
        }[backend]
    return json.dumps({"tools": tools}, indent=2) + "\n"


def _frontend_coder_text(config: ProjectConfig) -> str:
    frontend = _effective_frontend_stack(config)
    if frontend == "react":
        body = "Use functional components, strict DTO typing, modern hook-based structure, Tailwind utility classes, and composition patterns."
    elif frontend == "angular":
        body = "Use standalone components, strict typing, Angular CLI conventions, Tailwind utility classes, and reuse services/adapters instead of ad-hoc logic."
    elif frontend == "blazor":
        body = "Use component-based UI, strong typing, Tailwind utility classes, and standard project conventions with reusable service boundaries."
    elif frontend == "solid":
        body = "Use SolidJS components, signal-driven state, Tailwind utility classes, lightweight Vite conventions, and component composition over custom reinvention."
    elif frontend == "console":
        body = "Use terminal prompts, command menus, clear status output, and avoid browser UI entirely."
    else:
        body = "Use component-based UI, strict typing where applicable, Tailwind utility classes, standard Vue conventions, and reusable composition patterns."
    return (
        f"# Frontend Coder\n\n{body}\n"
        "Follow the framework constitution before implementing any frontend change.\n"
        "Do not create a frontend module unless the proposal and tasks already exist.\n"
        "Prefer the stack generator or scaffold command first, then edit only the delta.\n"
        "**Before implementing:** run `python .spec/check-pre-implement.py` and fix any violations.\n"
        "**After session:** update `.spec/current-session.md` with new state.\n"
        f"{_pattern_guidance_text()}"
        "Only use analyzer_errors.log for syntax debugging.\n"
        "Workflow: read architecture, verify scope, implement delta, then run the project tool.\n"
        "Done when the change is isolated, validated, and mapped back to the approved task.\n"
    )


def _frontend_tools_json(config: ProjectConfig) -> str:
    frontend = _effective_frontend_stack(config)
    tool = {
        "react": "npm run lint",
        "angular": "ng lint",
        "blazor": "dotnet build",
        "vue": "npm run lint",
        "solid": "npm run lint",
        "console": {
            "dotnet": "dotnet build",
            "python": "python -m py_compile main.py",
            "node": "npm run lint",
        }[_backend_family(config.backend_stack)],
    }[frontend]
    return json.dumps({"tools": [tool]}, indent=2) + "\n"


def _iter_directories(paths: Iterable[str]) -> list[str]:
    directories = set()
    for path in paths:
        current = Path(path)
        for parent in list(current.parents):
            if str(parent) in {".", ""}:
                continue
            directories.add(parent.as_posix().rstrip("/"))
    return sorted(directories, key=len)


def generate_project(config: ProjectConfig) -> Path:
    _validate_config(config)
    output_root = _project_root(config)
    output_root.mkdir(parents=True, exist_ok=True)

    files = _base_files(config)
    for directory in _iter_directories(files.keys()):
        (output_root / Path(directory)).mkdir(parents=True, exist_ok=True)

    for relative_path, content in files.items():
        destination = output_root / Path(relative_path)
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(content, encoding="utf-8")

    # Verify the core artifacts were written before returning.
    required = [
        output_root / "SddTemplate.vstemplate",
        output_root / ".spec-hub" / "project.md",
        output_root / ".ai-core" / "pm-agent.md",
    ]
    missing = [path for path in required if not path.exists()]
    if missing:
        raise IOError(f"Failed to create required files: {missing}")

    return output_root


def build_zip_bytes(config: ProjectConfig) -> bytes:
    _validate_config(config)
    files = _base_files(config)
    root = _project_folder(config).as_posix()
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as archive:
        for directory in _iter_directories(files.keys()):
            archive.writestr(f"{root}/{Path(directory).as_posix()}/", "")
        for relative_path, content in files.items():
            archive.writestr(f"{root}/{relative_path}", content)
    return buffer.getvalue()


def resolve_workspace_file(root: Path, relative_path: str) -> Path:
    target = (root / relative_path).resolve()
    resolved_root = root.resolve()
    if resolved_root not in target.parents and target != resolved_root:
        raise ValueError("Path escapes workspace root")
    return target


def read_workspace_file(root: Path, relative_path: str) -> str:
    path = resolve_workspace_file(root, relative_path)
    return path.read_text(encoding="utf-8")


def write_workspace_file(root: Path, relative_path: str, content: str) -> None:
    path = resolve_workspace_file(root, relative_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def _pre_implement_check_text() -> str:
    here = Path(__file__).resolve().parent.parent
    script = here / ".spec" / "check-pre-implement.py"
    if script.is_file():
        return script.read_text(encoding="utf-8")
    return ""


def _session_state_text() -> str:
    return (
        "# Current Session\n\n"
        "> Lee este archivo al inicio de CADA nuevo chat.\n"
        "> Si esta vacio o dice 'no active session', empieza desde cero.\n\n"
        "* *Active Change ID*: no active session\n"
        "* *Workflow step*: none\n"
        "* *Last action*: none\n"
        "* *Last commit*: none\n"
        "* *Next action*: define what to work on\n"
        "* *Decisions / blockers*: none\n"
    )


def _context_summary_text() -> str:
    here = Path(__file__).resolve().parent.parent
    script = here / ".spec" / "context-summary.py"
    if script.is_file():
        return script.read_text(encoding="utf-8")
    return ""


def list_workspace_files(root: Path) -> list[str]:
    resolved_root = resolve_workspace_root(root)
    if resolved_root is None:
        return []
    files: list[str] = []
    for path in resolved_root.rglob("*"):
        if path.is_file():
            files.append(path.relative_to(resolved_root).as_posix())
    return sorted(files)


def resolve_workspace_root(root: Path, max_depth: int = 5) -> Path | None:
    resolved_root = root.resolve()
    if not resolved_root.exists():
        return None

    visited: set[Path] = set()
    queue: list[tuple[Path, int]] = [(resolved_root, 0)]
    candidates: list[Path] = []

    while queue and len(candidates) <= 1:
        current, depth = queue.pop(0)
        if current in visited:
            continue
        visited.add(current)
        if (current / "SddTemplate.vstemplate").exists():
            return current
        if depth < max_depth:
            try:
                for child in current.iterdir():
                    if child.is_dir() and not child.name.startswith("."):
                        queue.append((child, depth + 1))
            except PermissionError:
                continue

    if len(candidates) == 1:
        return candidates[0]
    return resolved_root
