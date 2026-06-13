# Minimum Architecture

## Entities
- ProjectConfig: project_name, backend_stack, frontend_stack, deployment_method, output_dir, local_path, discovery, template_type.
- WorkspaceFile: path + content.
- ValidationResult: errors, warnings.

## API
- POST /generate — genera proyecto (ZIP o local).
- GET /workspace-files?root= — lista archivos del workspace.
- GET /workspace-file?root=&path= — lee un archivo.
- PUT /workspace-file — escribe/actualiza un archivo.
- POST /validate — valida trazabilidad del workspace.

## Screens
- / (HomePage) — dashboard con acceso a crear, guía, abrir workspace.
- /create (CreatePage) — formulario de generación de proyecto.
- /guide (GuidePage) — documentación completa del framework.
- /open (OpenPage) — abre workspace por ruta absoluta.
- /workspace (WorkspacePage) — editor Markdown con árbol, pestañas, preview y paleta de comandos.

## Permissions
- Sin autenticación (ejecución local). Toda la persistencia es en localStorage y sistema de archivos local.
