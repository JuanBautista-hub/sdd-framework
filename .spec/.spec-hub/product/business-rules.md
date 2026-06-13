# Business Rules

## Validations
- Todo workspace generado debe contener .spec/SDD-README.md, .spec/.spec-hub/, client-brief/, proposals/, tasks/, stable/.
- La validación de trazabilidad debe cruzar Change IDs entre proposals, tasks y stable.
- El generador debe soportar al menos 3 backends (python, dotnet, node) y 5 frontends (react, angular, vue, solid, blazor).
- Los templates (blank, demo_login, demo_console, demo_existing, demo_jira) definen archivos específicos además de la base común.

## Exceptions
- Si el directorio de salida no existe, debe crearse automáticamente.
- Si un workspace root no tiene SddTemplate.vstemplate, debe resolverse hacia arriba en el árbol.
- La importación ZIP debe funcionar incluso si algunos archivos tienen encoding no UTF-8.
