# Reglas de Negocio Globales (Constitución del Sistema)

## 1. Políticas de Control, Privacidad y Seguridad (Invariantes Globales)
> Estas reglas representan condiciones que NUNCA deben violarse bajo ninguna circunstancia técnica en ningún módulo.

* *BR-GLOBAL-01 (Multi-tenancy Estricto):* Ningún usuario o cliente de una organización puede listar, modificar, leer o inferir datos pertenecientes a otra organización. El aislamiento de datos es absoluto.
* *BR-GLOBAL-02 (Moneda Base de Cálculo):* Todos los cálculos, transacciones financieras y registros en bases de datos deben procesarse e internamente en USD (Dólares Americanos), independientemente de la moneda de despliegue visual.
* *BR-GLOBAL-03 (Auditoría Inmutable):* Toda acción de creación, modificación o eliminación de registros críticos (usuarios, pagos, inventario) debe escribir un log de auditoría inmutable no editable.
