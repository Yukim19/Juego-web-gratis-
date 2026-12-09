---
title: "Práctica: Diseño de Bases de Datos con Ciberseguridad — FajardoTech Solutions"
subtitle: "COMP2700 – Ciberseguridad · Universidad Interamericana de Puerto Rico, Recinto de Fajardo"
author:
  - "Juan M. Cardona Montañez"
  - "Dylan Robles Feliciano"
---

# 1. Diseño relacional

![Diagrama entidad-relación](er.png)

| Relación | Cardinalidad |
|---|---|
| Departamentos → Empleados | 1 : N |
| Empleados → Equipos | 1 : N |
| Empleados → Usuarios | 1 : 0..1 (`id_empleado` es UNIQUE) |
| Usuarios → Auditoria | 1 : N (opcional, para registrar intentos con usuarios inexistentes) |

**Normalización (3FN):** cada dato vive en un solo lugar (el departamento se guarda una vez y los empleados lo referencian), no hay grupos repetidos (los equipos van en su propia tabla) y todos los atributos dependen solo de la clave primaria. Las claves foráneas usan `ON DELETE RESTRICT`: no se puede borrar un departamento con empleados ni un empleado con equipos o cuenta.

**Mejoras sobre el enunciado:** validación de formato de email, índices en claves foráneas y en `Auditoria`, columnas `intentos_fallidos` y `bloqueado_hasta` en `Usuarios`, y `Auditoria` ampliada (`resultado`, `origen`, `tipo_evento`, `username_intento`, `db_usuario`, `detalle` JSONB y cadena de hashes).

# 2. Creación de tablas y datos de prueba (Actividad 1, Reto 1)
Script: `sql/01_esquema.sql` y `sql/02_datos_y_join.sql`. Se insertaron 3 departamentos, 5 empleados y 5 equipos. La consulta `JOIN` usa `LEFT JOIN` para mostrar también a Carlos Vega, que no tiene equipos (resultado en `evidencia/resultados_laboratorio.txt`).

# 3. Roles y control de acceso (Actividad 2, Reto 2)
Se aplicó **mínimo privilegio**: `REVOKE ALL … FROM PUBLIC`, tres roles `NOLOGIN` (administrador, analista, consulta) y cuentas de prueba con `LOGIN` que heredan cada rol. Extras: la columna `password_hash` **no es legible ni por el administrador** (permiso por columnas); solo el rol interno `app_auth` la maneja; `Auditoria` solo la puede leer el administrador.

Resultado real de la prueba (cada operación se ejecutó con la cuenta correspondiente):

| Prueba | admin_ana | analista_luis | consulta_maria |
|---|---|---|---|
| SELECT empleados | Permitido | Permitido | Permitido |
| INSERT departamento | Permitido | Permitido | **Denegado** |
| UPDATE empleado | Permitido | Permitido | **Denegado** |
| DELETE equipo/empleado | Permitido | **Denegado** | **Denegado** |
| SELECT password_hash | Denegado | Denegado | Denegado |
| SELECT Auditoria | Permitido | Denegado | Denegado |
| UPDATE/DELETE Auditoria | Denegado | Denegado | Denegado |

`consulta_maria` intentando eliminar un empleado: `ERROR: permission denied for table empleados`.

# 4. Protección de contraseñas (Actividad 3, Reto 3)
Se usa **Argon2id** (librería `argon2-cffi`) con sal aleatoria de 16 bytes, 64 MiB de memoria, 3 iteraciones y 4 hilos. Dos hashes de la misma contraseña salen distintos por la sal. Ventajas: es *memory-hard*, lo que encarece los ataques con GPU; si se filtra la tabla, el atacante no obtiene las contraseñas. Además: política de contraseña mínima (12 caracteres, mayúsculas, minúsculas y números), mensaje de error genérico, verificación con hash falso cuando el usuario no existe (evita enumerar usuarios por tiempo de respuesta), bloqueo de 15 minutos tras 5 fallos y re-hash automático si se suben los parámetros (`app/auth.py`).

# 5. Auditoría (Actividad 4, Reto 4)
- Todo intento de inicio de sesión queda registrado, **incluso con un usuario que no existe** (`id_usuario` NULL + `username_intento`), con resultado, origen (IP) y motivo.
- Triggers registran automáticamente INSERT/UPDATE/DELETE en Empleados, Equipos, Departamentos y Usuarios con valores *antes y después* y el usuario de base de datos que lo hizo (los hashes nunca se copian al log).
- **Inmutabilidad:** se revocó UPDATE/DELETE/TRUNCATE, solo se escribe mediante la función `registrar_evento` (`SECURITY DEFINER`), y un trigger bloquea cualquier modificación, incluso del superusuario.
- **Detección de manipulación:** cada registro guarda el SHA-256 del anterior (cadena de hashes). Con un ataque simulado (trigger desactivado y un `FALLO` convertido en `EXITO`), `verificar_cadena_auditoria()` detectó el registro alterado.

# 6. Prevención de inyección SQL (Actividad 5, Reto 5)
**Por qué es más segura la consulta parametrizada:** el SQL y los datos viajan por separado. La estructura de la consulta queda fija y el valor del usuario siempre se trata como un literal, nunca como código; el driver escapa las comillas. En la concatenación, el usuario puede cambiar el significado de la consulta.

Prueba controlada (resultados completos en la evidencia):

| Entrada | Código vulnerable | Código parametrizado |
|---|---|---|
| `' OR '1'='1` | Devolvió **los 3 usuarios** | 0 filas |
| `x' UNION SELECT username, password_hash …` | **Filtró los hashes** | 0 filas |
| `O'Brien` | Error de sintaxis | 0 filas (sin error) |
| `'; DROP TABLE Equipos; --` | La tabla fue eliminada (se revirtió con ROLLBACK de laboratorio) | No aplicable |

Defensa en profundidad: aun con una inyección, la cuenta `consulta_maria` no puede ejecutar `DROP TABLE` (permiso denegado). Otras capas: validar entradas y usar una cuenta con mínimo privilegio en la aplicación.

# 7. Respaldo y recuperación (Actividad 6, Reto 6)
**Política propuesta**

| Elemento | Medida |
|---|---|
| Frecuencia | Completo diario + WAL/incremental cada hora (RPO ≤ 1 h) |
| Cifrado | AES-256 (openssl, PBKDF2 200 000 iteraciones); la clave se guarda aparte, en un gestor de secretos |
| Almacenamiento | Regla 3-2-1: 3 copias, 2 medios, 1 fuera del sitio (inmutable / *offline*) |
| Control de acceso | Cuenta `usuario_respaldo` solo lectura (`pg_read_all_data`); los archivos con permisos 600 |
| Integridad | SHA-256 por archivo |
| Retención | 7 diarios, 4 semanales, 12 mensuales |
| Pruebas | Restauración de prueba mensual y tras cada cambio de esquema |

**Prueba realizada:** `pg_dump -F c` → SHA-256 → cifrado AES-256 → se borró el archivo sin cifrar → descifrado → verificación del hash → `pg_restore` en `fajardotech_restore`. Los conteos (3/5/5/3/20) y el MD5 del contenido de Empleados coinciden con la base original. Nota: el enunciado usa `cybertech.backup` y `CyberTechDB`, pero la base se llama `FajardoTechDB`; se corrigió.

# 8. Simulación de incidentes

| # | Incidente | Control adecuado |
|---|---|---|
| 1 | Empleado intenta borrar registros con cuenta de consulta | Control de acceso RBAC |
| 2 | Atacante inyecta SQL en el formulario de búsqueda | Consultas parametrizadas |
| 3 | Se filtra la tabla Usuarios con hashes | Utilizar Argon2id con sal aleatoria |
| 4 | Un administrador modifica registros críticos | Revisar auditorías protegidas |

# 9. Riesgos identificados y controles implementados

| Riesgo | Control |
|---|---|
| Acceso/cambios no autorizados | RBAC, mínimo privilegio, `REVOKE` a PUBLIC |
| Robo de credenciales | Argon2id + sal, bloqueo por intentos, columnas de hash ocultas |
| Inyección SQL | Consultas parametrizadas + permisos mínimos |
| Manipulación de evidencias | Auditoría solo-inserción con cadena de hashes |
| Pérdida de datos | Respaldos cifrados y pruebas de restauración |
| Datos inconsistentes | PK/FK, UNIQUE, CHECK, `ON DELETE RESTRICT` |

**Limitaciones del laboratorio:** el servidor de pruebas usa autenticación `trust` local; en producción se debe usar `scram-sha-256`, TLS, `pgaudit`, gestión de secretos y reglas de red.

# 10. Reflexión final
**¿Qué pasaría si todos los empleados usaran una misma cuenta de administrador?**

1. **Sin trazabilidad (no repudio):** la auditoría no puede decir quién hizo qué; ante un borrado o fraude nadie es responsable. *Mitigación:* una cuenta por persona y auditoría con identidad individual.
2. **Violación del mínimo privilegio:** cualquier empleado, o un atacante que robe una sola contraseña, puede leer, modificar o borrar todo (incluso la auditoría y los respaldos). Un error humano o un malware se convierte en desastre. *Mitigación:* RBAC con roles por función, separación de funciones y cuentas administrativas solo para tareas específicas.
3. **Credencial compartida y difícil de revocar:** la contraseña circula entre muchos; cuando alguien se va hay que cambiarla para todos, y es casi imposible saber si se filtró. Se vuelve un objetivo único (*single point of failure*). *Mitigación:* cuentas individuales, MFA, rotación, revocación inmediata al terminar el empleo y bóveda de secretos con acceso temporal (*just-in-time*).
4. **Incumplimiento normativo:** se dificulta cumplir con auditorías y regulaciones que exigen control de accesos individuales. *Mitigación:* revisiones periódicas de privilegios.
