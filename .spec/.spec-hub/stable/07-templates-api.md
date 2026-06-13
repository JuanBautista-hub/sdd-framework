# Stable: Templates API — Endpoint de descubrimiento dinámico

* *Change ID*: chg-20260612-templates-api
* *Status*: stable

## Scope
Endpoint REST que expone los templates registrados en `TemplateRegistry` para que el frontend los descubra dinámicamente.

## Business Rules
1. `GET /templates` debe retornar un array JSON, nunca `null` ni `undefined`.
2. Cada elemento debe contener `type` (string), `label` (string), `description` (string).
3. El endpoint no requiere autenticación ni parámetros.
4. El frontend debe cargar los templates al montar el componente y antes de que el usuario interactúe con el formulario.

## API Contract

```
GET /templates
→ 200 application/json
  [
    {"type": "blank", "label": "Blank template", "description": "..."},
    {"type": "demo_login", "label": "Demo login template", "description": "..."},
    ...
  ]
```

## Validation Criteria
- `GET /templates` responde con 200 y content-type JSON.
- La respuesta incluye exactamente los 5 templates registrados.
- Cada entrada tiene `type`, `label`, `description` como strings no vacíos.
- El frontend renderiza el `<select>` con las opciones del API.
- Ningún test existente falla.

## Frontend Contract
- `TemplateInfo` { type: string, label: string, description: string }
- `getTemplates()` → `Promise<TemplateInfo[]>`
- `model.template_type` es `string` (sin union type restringido)
- `<select>` usa `*ngFor` sobre `templates`
