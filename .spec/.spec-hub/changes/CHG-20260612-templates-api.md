# Change Record: Templates API — Endpoint de descubrimiento dinámico

- **Change ID:** CHG-20260612-templates-api
- **Fecha:** 2026-06-12
- **Responsable:** SDD Framework Team

## Resumen del Cambio
Adición de endpoint `GET /templates` que expone los templates registrados en `TemplateRegistry`, y refactor del frontend para consumirlos dinámicamente en lugar de tenerlos hardcodeados.

## Plataformas Afectadas
- Backend Python (sdd_web.py — nuevo endpoint)
- Frontend Angular (api.service.ts, models.ts, create-page.component.ts)

## Archivos Modificados
- sdd_web.py (nuevo endpoint GET /templates, 5 LOCs)
- frontend/src/app/core/models.ts (nueva interface TemplateInfo, template_type → string)
- frontend/src/app/core/api.service.ts (nuevo método getTemplates)
- frontend/src/app/pages/create-page.component.ts (OnInit, *ngFor dinámico, string en vez de union type)
- tests/test_web_app.py (nuevo test para GET /templates)

## Criterios de Aceptación Cumplidos
- `GET /templates` retorna lista con type, label, description de cada template registrado
- Frontend carga templates dinámicamente al montar el componente
- `demo_jira` visible en el frontend sin hardcodeo
- Todos los tests existentes pasan (30+)
- Sin regresiones en generación de proyectos

## Sign-off
- **Aprobado por:** SDD Framework Team
- **Fecha:** 2026-06-12
