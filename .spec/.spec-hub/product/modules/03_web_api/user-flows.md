# Flujos de Usuario: Web API

1. El frontend envía POST /generate con configuración del proyecto.
2. La API genera el workspace y retorna JSON con archivos creados o ZIP.
3. El frontend consulta GET /workspace-files para poblar el árbol de archivos.
4. El usuario edita un archivo → PUT /workspace-file.
5. El usuario solicita validación → POST /validate.
