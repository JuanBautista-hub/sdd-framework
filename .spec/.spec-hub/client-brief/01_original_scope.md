# Client Brief Original: SDD Framework Generator

## 1. Información General del Cliente
- *Nombre del Stakeholder/Cliente:* Equipo de plataforma que necesita estandarizar el desarrollo de proyectos con trazabilidad de especificaciones.
- *Canal de Recepción:* Necesidad interna de orden y trazabilidad en proyectos con múltiples stacks.
- *Fecha de Registro:* [2026-06-12]

## 2. El Problema Crudo (Contexto del Cliente)
> El equipo necesita un framework que obligue a documentar especificaciones antes de implementar, y que genere workspaces estandarizados con trazabilidad puntual.

- *¿Cuál es el dolor actual?* Los proyectos se implementan sin especificaciones trazables; no hay forma de verificar qué требований cubre cada cambio.
- *¿Qué espera que haga el software?* Generar workspaces SDD completos (brief → proposal → tasks → stable → implement → verify), validar trazabilidad, y proveer una UI web para navegar y editar las especificaciones.

## 3. Requerimientos Funcionales Solicitados (Lluvia de Ideas)
- [x] Generar workspaces SDD con estructura canónica de directorios y archivos.
- [x] Soportar múltiples templates: blank, demo_login, demo_console, demo_existing, demo_jira.
- [x] Soportar múltiples stacks: Python, .NET, Node; frontends Angular, React, Vue, Solid, Blazor.
- [x] Web API REST para generar proyectos, leer/escribir archivos del workspace y validar trazabilidad.
- [x] CLI para generación local y empaquetado ZIP.
- [x] UI web Angular 20 con editor Markdown en vivo, árbol de archivos, vista previa y paleta de comandos SDD.
- [x] Validador de trazabilidad que cruce client-brief, proposals, tasks y stable specs.

## 4. Restricciones del Cliente y Presupuesto
- *Límite de Tiempo (Deadline):* MVP funcional en la primera iteración.
- *Restricciones Tecnológicas:* Debe funcionar en local sin dependencias externas (sin nube, sin base de datos).
- *Stack del framework:* Python 3.14+, FastAPI, Angular 20, Tailwind CSS.
