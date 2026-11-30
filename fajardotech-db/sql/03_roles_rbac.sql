-- =====================================================================
-- Actividad 2: RBAC (principio de mínimo privilegio)
-- =====================================================================
CREATE ROLE administrador NOLOGIN;
CREATE ROLE analista      NOLOGIN;
CREATE ROLE consulta      NOLOGIN;
-- Rol interno de la aplicación: es el único que toca Usuarios (hashes).
CREATE ROLE app_auth      NOLOGIN;
-- Rol de respaldos: solo lectura de todo (PostgreSQL 14+)
CREATE ROLE rol_respaldo  NOLOGIN;
GRANT pg_read_all_data TO rol_respaldo;

REVOKE ALL ON SCHEMA public FROM PUBLIC;
REVOKE ALL ON ALL TABLES    IN SCHEMA public FROM PUBLIC;
REVOKE ALL ON ALL SEQUENCES IN SCHEMA public FROM PUBLIC;
REVOKE ALL ON ALL FUNCTIONS IN SCHEMA public FROM PUBLIC;
-- Lo que se cree en el futuro tampoco debe ser público
ALTER DEFAULT PRIVILEGES IN SCHEMA public REVOKE ALL ON TABLES FROM PUBLIC;
ALTER DEFAULT PRIVILEGES IN SCHEMA public REVOKE EXECUTE ON FUNCTIONS FROM PUBLIC;

GRANT USAGE ON SCHEMA public TO administrador, analista, consulta, app_auth, rol_respaldo;

-- Tablas de negocio (matriz del enunciado)
GRANT SELECT, INSERT, UPDATE, DELETE ON Departamentos, Empleados, Equipos TO administrador;
GRANT SELECT, INSERT, UPDATE         ON Departamentos, Empleados, Equipos TO analista;
GRANT SELECT                         ON Departamentos, Empleados, Equipos TO consulta;

-- Secuencias: INSERT necesita USAGE; solo quien inserta
GRANT USAGE, SELECT ON ALL SEQUENCES IN SCHEMA public TO administrador, analista;

-- Usuarios: el administrador ve la cuenta pero NUNCA el hash (permiso por columna)
GRANT SELECT (id_usuario, id_empleado, username, rol, activo, intentos_fallidos, bloqueado_hasta)
      ON Usuarios TO administrador;
GRANT INSERT, UPDATE (activo, rol) ON Usuarios TO administrador;
-- Solo el componente de autenticación maneja password_hash e intentos
GRANT SELECT, INSERT, UPDATE ON Usuarios TO app_auth;

-- Auditoría: lectura solo para administrador. Nadie puede UPDATE/DELETE/TRUNCATE.
GRANT SELECT ON Auditoria TO administrador;
REVOKE INSERT, UPDATE, DELETE, TRUNCATE ON Auditoria FROM PUBLIC, administrador, analista, consulta, app_auth;

-- Cuentas de prueba (Reto 2). Contraseñas SOLO de laboratorio.
CREATE ROLE admin_ana     LOGIN PASSWORD 'Lab-Admin-2026!'    IN ROLE administrador;
CREATE ROLE analista_luis LOGIN PASSWORD 'Lab-Analista-2026!' IN ROLE analista;
CREATE ROLE consulta_maria LOGIN PASSWORD 'Lab-Consulta-2026!' IN ROLE consulta;
CREATE ROLE app_login     LOGIN PASSWORD 'Lab-App-2026!'      IN ROLE app_auth;
CREATE ROLE usuario_respaldo LOGIN PASSWORD 'Lab-Backup-2026!' IN ROLE rol_respaldo;
