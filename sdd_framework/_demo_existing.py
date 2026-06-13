from __future__ import annotations

from datetime import date

from .generator import ProjectConfig, _backend_family, _stack_label, _normalize_frontend
from .registry import TemplateManifest, TemplateProvider


class DemoExistingTemplate(TemplateProvider):
    def manifest(self) -> TemplateManifest:
        return TemplateManifest(
            type="demo_existing",
            label="Demo Existing Projects",
            description="Technology-agnostic inventory of existing projects",
        )

    def extra_files(self, config: ProjectConfig) -> dict[str, str]:
        backend_label = _stack_label(_backend_family(config.backend_stack))
        frontend_label = _stack_label(_normalize_frontend(config.frontend_stack))
        today = date.today().isoformat()
        return {
            ".spec-hub/proposals/existing-projects.md": (
                "# Proposal: Existing Projects Demo\n\n"
                "## Problem\n"
                "El equipo necesita una forma de documentar, clasificar y priorizar proyectos existentes sin asumir una tecnología única.\n\n"
                "## Proposed Change\n"
                "Crear un demo agnóstico a la tecnología para inventariar proyectos existentes con su stack, dueño, estado, riesgos y próximos pasos.\n\n"
                "## Expected Impact\n"
                "- Visibilidad de la cartera existente\n"
                "- Priorización de mantenimiento y modernización\n"
                "- Base común para proyectos heterogéneos\n\n"
                "## Out of Scope\n"
                "- Migración automática de código\n"
                "- Reescritura del stack\n"
                "- Decisiones de arquitectura específicas por tecnología\n\n"
                "## Notes\n"
                "La propuesta debe mantener neutralidad tecnológica y capturar metadatos normalizados.\n"
            ),
            ".spec-hub/tasks/existing-projects.md": (
                "# Tasks: Existing Projects Demo\n\n"
                "## Analysis\n"
                "- Identificar los metadatos mínimos por proyecto\n"
                "- Definir criterios de estado y riesgo\n"
                "- Definir cómo importar o registrar proyectos existentes\n\n"
                "## Implementation\n"
                "- Crear el catálogo de proyectos\n"
                "- Permitir alta y edición de metadatos\n"
                "- Clasificar stack, dueño, estado y prioridad\n"
                "- Mostrar filtros y búsqueda\n"
                "- Registrar notas y próximos pasos\n\n"
                "## Validation\n"
                "- Verificar que se puedan registrar proyectos heterogéneos\n"
                "- Verificar que el preset no dependa de una tecnología específica\n"
                "- Verificar lectura clara del inventario\n\n"
                "## Deliverable\n"
                "- Demo funcional para gestionar proyectos existentes\n"
            ),
            ".spec-hub/stable/existing-projects.md": (
                "# Existing Projects Specification\n\n"
                "## Purpose\n"
                "Provide a technology-agnostic inventory of existing projects and their operational status.\n\n"
                "## Scope\n"
                "### Included\n"
                "- Project registry\n"
                "- Stack metadata\n"
                "- Ownership and status\n"
                "- Risk and priority tagging\n"
                "- Search and filtering\n\n"
                "### Excluded\n"
                "- Stack-specific code migration\n"
                "- Automated refactoring\n"
                "- Technology lock-in\n\n"
                "## Users\n"
                "- Product owner\n"
                "- Tech lead\n"
                "- Delivery manager\n\n"
                "## Business Rules\n"
                "- Every project must have a name and owner\n"
                "- A project can use any technology stack\n"
                "- Archived projects remain read-only\n"
                "- Priority reflects business impact and operational risk\n\n"
                "## Functional Requirements\n"
                "- Register existing projects\n"
                "- Edit metadata without changing the technical stack contract\n"
                "- Search and filter the portfolio\n"
                "- Mark projects as active, paused, archived, or modernization candidate\n\n"
                "## Validation Criteria\n"
                "- Heterogeneous projects can be listed in one inventory\n"
                "- No technology-specific assumptions block the demo\n"
                "- Search and status updates remain stable\n"
            ),
            ".spec-hub/architecture/existing-projects-architecture.md": (
                "# Existing Projects Architecture\n\n"
                "## Purpose\n"
                "Define a technology-agnostic architecture for cataloging and managing existing projects.\n\n"
                "## Stack\n"
                f"- Backend: {backend_label}\n"
                f"- Frontend: {frontend_label}\n"
                "- Integration style: adapters per source system\n"
                "- UI style: consistent metadata forms and tables\n\n"
                "## Core Concepts\n"
                "- Project\n"
                "- Stack profile\n"
                "- Owner\n"
                "- Status\n"
                "- Risk level\n"
                "- Modernization note\n\n"
                "## Components\n"
                "- Registry service\n"
                "- Import adapter\n"
                "- Search/filter service\n"
                "- Metadata editor\n"
                "- Reporting view\n\n"
                "## Behavioral Notes\n"
                "- Each project is normalized into a common record shape.\n"
                "- Source-system differences must be isolated in adapters.\n"
                "- The demo should work even if projects use unrelated technologies.\n"
            ),
            ".spec-hub/product/modules/01_project_inventory/product-vision.md": (
                "# Visión del Módulo: Inventario de Proyectos Existentes\n\n"
                "## 1. Declaración de Valor\n"
                "* *Para:* líderes técnicos, product owners y delivery managers.\n"
                "* *Quiénes sufren de:* portafolios dispersos, stack heterogéneo y poca visibilidad.\n"
                "* *El módulo ofrece:* un inventario único para proyectos existentes con metadatos normalizados.\n"
                "* *A diferencia de:* hojas sueltas o herramientas atadas a una sola tecnología.\n"
            ),
            ".spec-hub/product/modules/01_project_inventory/business-rules.md": (
                "# Reglas de Negocio Locales: Inventario de Proyectos\n\n"
                "* *BR-PI-01:* Cada proyecto debe tener nombre, dueño y estado.\n"
                "* *BR-PI-02:* El stack puede ser cualquiera y debe registrarse como metadato, no como restricción.\n"
                "* *BR-PI-03:* Los proyectos archivados no se editan sin reactivación explícita.\n"
                "* *BR-PI-04:* Los proyectos en riesgo deben marcarse como candidatos a modernización.\n"
            ),
            ".spec-hub/product/modules/01_project_inventory/user-flows.md": (
                "# Flujos de Usuario y Escenarios lógicos: Inventario de Proyectos\n\n"
                "1. El usuario abre el catálogo de proyectos existentes.\n"
                "2. Registra o importa un proyecto con su stack y dueño.\n"
                "3. Clasifica el estado y el nivel de riesgo.\n"
                "4. Filtra, busca y revisa los proyectos por prioridad.\n"
            ),
            ".spec-hub/client-brief/01_original_scope.md": (
                "# Client Brief Original: Alcance Inicial del Proyecto\n\n"
                "## 1. Información General del Cliente\n"
                "* *Nombre del Stakeholder/Cliente:* Equipo de plataforma con varios proyectos vivos\n"
                f"* *Canal de Recepción:* Revisión de cartera interna\n"
                f"* *Fecha de Registro:* [{today}]\n\n"
                "## 2. El Problema Crudo (Contexto del Cliente)\n"
                "> El equipo necesita ver, clasificar y priorizar proyectos existentes sin depender de una tecnología concreta.\n\n"
                "* *¿Cuál es el dolor actual?* Cada proyecto vive en una pila distinta y no existe un inventario unificado.\n"
                "* *¿Qué espera que haga el software?* Centralizar metadatos, estado, dueño y riesgo de los proyectos existentes.\n\n"
                "## 3. Requerimientos Funcionales Solicitados (Lluvia de Ideas)\n"
                "* [ ] Registrar proyectos existentes con metadatos básicos.\n"
                "* [ ] Importar información desde fuentes diferentes.\n"
                "* [ ] Buscar, filtrar y clasificar por estado o riesgo.\n"
                "* [ ] Marcar proyectos candidatos a modernización.\n\n"
                "## 4. Restricciones del Cliente y Presupuesto\n"
                "* *Límite de Tiempo (Deadline):* MVP funcional en la primera iteración.\n"
                "* *Restricciones Tecnológicas:* Debe aceptar proyectos heterogéneos sin casarse con una sola tecnología.\n"
            ),
            ".spec-hub/client-brief/02_meeting_minutes.md": (
                "# Historial de Cliente: Minuta de Reunión / Descubrimiento Secuencial\n\n"
                "## 1. Identificación del Origen\n"
                "* *Identificador del Documento:* 02_Minuta_Proyectos_Existentes\n"
                f"* *Fecha del Acuerdo:* [{today}]\n"
                "* *Participantes clave:* Plataforma, delivery y producto\n\n"
                "## 2. Nuevos Requerimientos o Aclaraciones del Cliente\n"
                "> Registro de acuerdos para el inventario de proyectos existentes.\n\n"
                "* *Aclaración/Cambio 1:* El inventario debe aceptar proyectos con stacks distintos.\n"
                "* *Impacto estimado por el Framework:* Refuerza la neutralidad tecnológica del módulo.\n\n"
                "* *Aclaración/Cambio 2:* Cada proyecto debe mostrar dueño, estado y riesgo.\n"
                "* *Impacto estimado por el Framework:* Afecta el modelo de metadatos y el filtro principal.\n\n"
                "* *Aclaración/Cambio 3:* Los proyectos candidatos a modernización deben poder priorizarse sin reescribir el stack.\n"
                "* *Impacto estimado por el Framework:* Aumenta el peso del roadmap y de las notas de seguimiento.\n"
            ),
            ".spec-hub/product/vision-scope.md": (
                "# Vision Scope\n\n"
                "- Goal of the product: centralizar el inventario de proyectos existentes y su estado sin imponer una tecnología.\n"
                "- Success metrics: todos los proyectos relevantes quedan registrados, clasificados y filtrables.\n"
                "- Initial scope: catálogo de proyectos, metadatos normalizados, búsqueda, filtros y estado de modernización.\n"
                "- Primary users: producto, plataforma y liderazgo técnico.\n"
                "- First useful delivery: inventario navegable de proyectos existentes con un filtro claro por estado y riesgo.\n"
            ),
            ".spec-hub/product/business-rules.md": (
                "# Business Rules\n\n"
                "## Validations\n"
                "- Cada proyecto debe tener nombre, dueño y estado.\n"
                "- El stack es un metadato, no una limitación.\n"
                "- Los proyectos archivados no se editan directamente.\n"
                "- El riesgo y la prioridad deben poder coexistir por proyecto.\n\n"
                "## Exceptions\n"
                "- Permitir importación parcial cuando falten datos secundarios.\n"
                "- Solicitar confirmación antes de archivar un proyecto.\n"
                "- Mantener los proyectos heterogéneos en una misma vista.\n"
            ),
        }
