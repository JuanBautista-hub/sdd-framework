# Historial de Cliente: Minuta de Reunión / Descubrimiento Secuencial

## 1. Identificación del Origen
- *Identificador del Documento:* 02_Minuta_SDD_Framework
- *Fecha del Acuerdo:* [2026-06-12]
- *Participantes clave:* Plataforma, delivery y producto

## 2. Nuevos Requerimientos o Aclaraciones del Cliente
> Registro de acuerdos para el framework SDD.

- *Aclaración/Cambio 1:* El framework debe generar workspaces que funcionen sin conexión a internet.
- *Impacto estimado por el Framework:* Todo el contenido se genera localmente; sin dependencias externas.

- *Aclaración/Cambio 2:* La UI web debe permitir editar archivos Markdown y ver vista previa en vivo.
- *Impacto estimado por el Framework:* WorkspacePageComponent con editor dividido y preview renderizada en cliente.

- *Aclaración/Cambio 3:* El validador debe cruzar propuestas, tareas y estables por Change ID.
- *Impacto estimado por el Framework:* Módulo validator.py con parseo de metadatos y cross-referencing.

- *Aclaración/Cambio 4:* El proyecto debe dogfoodear su propia metodología SDD.
- *Impacto estimado por el Framework:* El .spec/ raíz es un workspace SDD autogestionado del propio framework.
