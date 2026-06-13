# Change Record: Web API REST

- **Change ID:** CHG-20260612-web-api
- **Fecha:** 2026-06-12
- **Responsable:** SDD Framework Team

## Resumen del Cambio
Implementación de la API REST FastAPI con endpoints para generar proyectos y gestionar workspaces.

## Plataformas Afectadas
- Backend Python (sdd_web.py)

## Archivos Modificados
- sdd_web.py
- tests/test_web_app.py

## Criterios de Aceptación Cumplidos
- /generate retorna ZIP con headers correctos
- /generate escribe archivos en modo local
- /workspace-file roundtrip preserva contenido
- Auto-resolve encuentra SddTemplate.vstemplate
- 4 templates funcionan via API

## Sign-off
- **Aprobado por:** SDD Framework Team
- **Fecha:** 2026-06-12
