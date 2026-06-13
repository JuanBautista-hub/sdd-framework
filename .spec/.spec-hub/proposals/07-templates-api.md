# Proposal: Templates API — Endpoint de descubrimiento dinámico

* *Change ID*: chg-20260612-templates-api
* *Status*: approved
* *Source brief*: client-brief/01_original_scope.md
* *Affected modules*: web, frontend
* *Expected code paths*: ../sdd_web.py, ../tests/test_web_app.py, ../frontend/src/app/core/api.service.ts, ../frontend/src/app/core/models.ts, ../frontend/src/app/pages/create-page.component.ts

## Problem

1. El frontend Angular tiene los templates hardcodeados en un `<select>` estático (`create-page.component.ts:16-21`). Añadir un nuevo template requiere modificar 3 archivos del frontend (HTML, TypeScript union type, y posiblemente la lógica de `onTemplateChange`).
2. No existe un endpoint que exponga los templates registrados en `TemplateRegistry`. Esto rompe el principio DRY: la fuente de verdad está en `registry.py` pero el frontend la desconoce.
3. El template `demo_jira` existe en el backend pero NO aparece en el frontend (ni en el select, ni en el union type, ni en la interface `GenerateRequest`).

## Proposed Change

Añadir un endpoint `GET /templates` que retorne la lista de templates desde `TemplateRegistry.all()`, y modificar el frontend para consumirlo dinámicamente.

## Implementation

### A. Backend — Nuevo endpoint GET /templates

```python
from sdd_framework.registry import TemplateRegistry

@app.get("/templates")
def list_templates() -> JSONResponse:
    return JSONResponse([
        {"type": m.type, "label": m.label, "description": m.description}
        for m in TemplateRegistry.all()
    ])
```

### B. Frontend — Modelos

Añadir `TemplateInfo` interface a `models.ts`:

```typescript
export interface TemplateInfo {
  type: string;
  label: string;
  description: string;
}
```

Quitar el union type restringido de `GenerateRequest.template_type` (`'blank' | 'demo_login' | ...`) y usar `string` genérico.

### C. Frontend — Servicio API

Añadir método `getTemplates()` a `ApiService`:

```typescript
async getTemplates(): Promise<TemplateInfo[]> {
  const response = await this.safeFetch(`${API_BASE}/templates`);
  if (!response || !response.ok) return [];
  return response.json();
}
```

### D. Frontend — Componente Create

- Cambiar el `<select>` de opciones hardcodeadas a `*ngFor="let t of templates"`.
- Implementar `OnInit` para cargar templates al montar el componente.
- Cambiar `model.template_type` a tipo `string` (en vez de union type).

## Expected Impact

- Al registrar un nuevo template en `TemplateRegistry`, el frontend lo muestra automáticamente sin tocar código frontend.
- `demo_jira` aparece en el frontend sin cambios adicionales.
- Elimina ~10 líneas de opciones hardcodeadas.
- Tests simples de integración para el endpoint.

## Out of Scope

- Eliminar el hardcodeo de stacks (backend/frontend) — esos también deberían venir del backend, pero es un cambio mayor.
- Validación dinámica de compatibilidad template ↔ stacks.

## Migration Path

1. Crear proposal, tasks, stable.
2. Añadir endpoint GET /templates en sdd_web.py.
3. Añadir TemplateInfo interface en models.ts; cambiar template_type a string.
4. Añadir getTemplates() en api.service.ts.
5. Refactorizar create-page.component.ts para OnInit + *ngFor dinámico.
6. Añadir test para GET /templates.
7. Verificar que todos los tests pasan.
