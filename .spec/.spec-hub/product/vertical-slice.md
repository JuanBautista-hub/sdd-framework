# Vertical Slice

- End-to-end feature: generar un workspace SDD desde la UI web (template blank), inspeccionar su árbol de archivos, editar un spec Markdown, validar trazabilidad, y descargar el proyecto como ZIP.
- Involves: CreatePageComponent → ApiService.generateProject → generator.py → WorkspacePageComponent (árbol + editor) → ApiService.validate → validator.py.
