from __future__ import annotations

from datetime import date

from .generator import ProjectConfig, _stack_label
from .registry import TemplateManifest, TemplateProvider


class DemoConsoleTemplate(TemplateProvider):
    def manifest(self) -> TemplateManifest:
        return TemplateManifest(
            type="demo_console",
            label="Demo Console",
            description="Terminal-first sample with commands, persistence, and no browser UI",
        )

    def extra_files(self, config: ProjectConfig) -> dict[str, str]:
        today = date.today().isoformat()
        return {
            ".spec-hub/client-brief/01_original_scope.md": (
                "# Client Brief Original: Console Demo\n\n"
                "## 1. Información General del Cliente\n"
                "* *Nombre del Stakeholder/Cliente:* Equipo interno de operaciones\n"
                f"* *Fecha de Registro:* [{today}]\n\n"
                "## 2. El Problema Crudo (Contexto del Cliente)\n"
                "> Necesitamos una aplicación de consola para operar tareas sin interfaz gráfica y con comandos claros.\n\n"
                "* *¿Cuál es el dolor actual?* La operación manual se hace en scripts sueltos y sin un flujo consistente.\n"
                "* *¿Qué espera que haga el software?* Ejecutar tareas comunes desde terminal con comandos simples y salida legible.\n\n"
                "## 3. Requerimientos Funcionales Solicitados (Lluvia de Ideas)\n"
                "* [ ] Mostrar menú principal en terminal.\n"
                "* [ ] Ejecutar comandos básicos para crear, listar y completar tareas.\n"
                "* [ ] Persistir datos en archivo local.\n"
                "* [ ] Salir limpiamente y mostrar estado final.\n\n"
                "## 4. Restricciones del Cliente y Presupuesto\n"
                "* *Límite de Tiempo (Deadline):* MVP funcional en la primera iteración.\n"
                "* *Restricciones Tecnológicas:* Sin interfaz web; uso exclusivo por terminal.\n"
            ),
            ".spec-hub/client-brief/02_meeting_minutes.md": (
                "# Historial de Cliente y Reuniones\n\n"
                "## Reunión 1\n"
                "* *Fecha:* [" + today + "]\n"
                "* *Participantes:* Operaciones y desarrollo\n"
                "* *Aclaración Principal:* La solución será una aplicación de consola, no una interfaz web.\n"
            ),
            ".spec-hub/product/vision-scope.md": (
                "# Visión del Producto\n\n"
                f"El proyecto {config.project_name.strip()} será una herramienta de consola para ejecutar operaciones comunes con una experiencia rápida, predecible y sin navegador.\n"
            ),
            ".spec-hub/product/business-rules.md": (
                "# Business Rules\n\n"
                "## Validations\n"
                "- Los comandos deben validarse antes de ejecutarse.\n"
                "- La aplicación debe mostrar ayuda cuando el comando sea inválido.\n\n"
                "## Exceptions\n"
                "- Si falta un argumento, solicitarlo por terminal.\n"
                "- Si falla el guardado, mostrar un mensaje y conservar el estado actual.\n"
            ),
            ".spec-hub/product/modules/01_cli_core/product-vision.md": (
                "# Visión del Módulo: Núcleo CLI\n\n"
                "## 1. Declaración de Valor\n"
                "* *Para:* operadores que trabajan desde terminal.\n"
                "* *Quiénes sufren de:* scripts dispersos y flujos inconsistentes.\n"
                "* *El módulo ofrece:* comandos claros, menú simple y confirmaciones explícitas.\n"
            ),
            ".spec-hub/product/modules/01_cli_core/business-rules.md": (
                "# Reglas de Negocio Locales: Núcleo CLI\n\n"
                "* *BR-CLI-01:* Los comandos inválidos deben rechazar la ejecución.\n"
                "* *BR-CLI-02:* Las acciones destructivas deben pedir confirmación.\n"
                "* *BR-CLI-03:* El estado debe persistir entre ejecuciones cuando sea posible.\n"
            ),
            ".spec-hub/product/modules/01_cli_core/user-flows.md": (
                "# Flujos de Usuario y Escenarios lógicos: CLI\n\n"
                "1. El usuario abre la terminal.\n"
                "2. La aplicación muestra el menú.\n"
                "3. El usuario ejecuta un comando.\n"
                "4. El sistema responde y actualiza el estado.\n"
            ),
            ".spec-hub/proposals/cli-demo.md": (
                "# Proposal: Console Demo\n\n"
                "## Problem\n"
                "Se necesita una demo sin interfaz gráfica para ejecutar tareas desde terminal.\n\n"
                "## Proposed Change\n"
                "Crear una aplicación de consola con comandos básicos, persistencia local y salida legible.\n"
            ),
            ".spec-hub/tasks/cli-demo.md": (
                "# Tasks: Console Demo\n\n"
                "## Implementation\n"
                "- Crear el entrypoint de consola.\n"
                "- Implementar menú o parser de comandos.\n"
                "- Guardar estado local.\n"
                "- Añadir ayuda y manejo de errores.\n"
            ),
            ".spec-hub/stable/cli-demo.md": (
                "# Console Demo Specification\n\n"
                "The product is a terminal-first demo with no browser UI.\n"
            ),
            ".spec-hub/architecture/cli-demo-architecture.md": (
                "# Console Demo Architecture\n\n"
                f"## Stack\n- Backend: {_stack_label(config.backend_stack)}\n- Frontend: Console\n- UI: Terminal prompts\n\n"
                "## Components\n"
                "- Command dispatcher\n"
                "- Input parser\n"
                "- Persistence adapter\n"
                "- Console renderer\n"
            ),
        }
