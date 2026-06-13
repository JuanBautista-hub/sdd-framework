# Flujos de Usuario: CLI

1. El usuario ejecuta `python -m sdd_framework.cli --name mi-proyecto --backend python --frontend angular`.
2. El CLI procesa los argumentos, normaliza stacks y genera el workspace.
3. Si --deployment zip, escribe un archivo .zip en el directorio de salida.
4. Si --deployment local, escribe los archivos directamente en el sistema de archivos.
