# Flujos de Usuario: Validador de Trazabilidad

1. El usuario invoca la validación desde la API (/validate) o desde el pipeline.
2. El validador escanea recursivamente el workspace en busca de archivos Markdown.
3. Parsea metadatos (Change ID, Status, Source brief, Affected modules).
4. Cruza referencias entre proposals, tasks y stable specs.
5. Retorna lista de errores y warnings.
