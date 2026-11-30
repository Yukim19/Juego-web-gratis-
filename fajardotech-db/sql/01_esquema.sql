-- =====================================================================
-- FajardoTechDB - Actividad 1: Tablas, claves e integridad referencial
-- (Mejoras sobre el enunciado: CHECK, índices, columnas extra y FK con
--  ON DELETE RESTRICT explícito para evitar borrados en cascada accidentales)
-- =====================================================================
CREATE EXTENSION IF NOT EXISTS pgcrypto;   -- gen_random_bytes / digest

CREATE TABLE Departamentos (
    id_departamento INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    nombre          VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE Empleados (
    id_empleado     INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    nombre          VARCHAR(100) NOT NULL,
    email           VARCHAR(150) NOT NULL UNIQUE
                    CHECK (email ~* '^[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}$'),
    id_departamento INT NOT NULL,
    FOREIGN KEY (id_departamento)
        REFERENCES Departamentos(id_departamento) ON DELETE RESTRICT
);

CREATE TABLE Usuarios (
    id_usuario        INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    id_empleado       INT NOT NULL UNIQUE,
    username          VARCHAR(50) NOT NULL UNIQUE,
    password_hash     TEXT NOT NULL,            -- Argon2id (nunca texto plano)
    rol               VARCHAR(20) NOT NULL
                      CHECK (rol IN ('admin', 'analista', 'consulta')),
    activo            BOOLEAN NOT NULL DEFAULT TRUE,
    intentos_fallidos INT NOT NULL DEFAULT 0 CHECK (intentos_fallidos >= 0),
    bloqueado_hasta   TIMESTAMPTZ,              -- bloqueo temporal anti fuerza bruta
    FOREIGN KEY (id_empleado)
        REFERENCES Empleados(id_empleado) ON DELETE RESTRICT
);

CREATE TABLE Equipos (
    id_equipo    INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    id_empleado  INT NOT NULL,
    tipo         VARCHAR(50) NOT NULL,
    numero_serie VARCHAR(100) NOT NULL UNIQUE,
    FOREIGN KEY (id_empleado)
        REFERENCES Empleados(id_empleado) ON DELETE RESTRICT
);

-- Auditoría ampliada (Reto 4): sirve también para intentos fallidos con
-- usuarios inexistentes, por eso id_usuario es opcional y se guarda el
-- username que se intentó usar.
CREATE TABLE Auditoria (
    id_auditoria      BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    id_usuario        INT REFERENCES Usuarios(id_usuario),
    username_intento  VARCHAR(100),
    tipo_evento       VARCHAR(40)  NOT NULL,    -- LOGIN, CAMBIO_DATOS, PERMISOS...
    accion            VARCHAR(100) NOT NULL,
    resultado         VARCHAR(10)  NOT NULL DEFAULT 'EXITO'
                      CHECK (resultado IN ('EXITO', 'FALLO')),
    origen            VARCHAR(45),              -- IP del cliente (IPv4/IPv6)
    db_usuario        NAME NOT NULL DEFAULT session_user,
    detalle           JSONB,
    fecha             TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    hash_previo       BYTEA,                    -- cadena de hashes (evidencia de manipulación)
    hash_registro     BYTEA
);

-- Índices para consultas frecuentes y de investigación
CREATE INDEX idx_empleados_depto   ON Empleados(id_departamento);
CREATE INDEX idx_equipos_empleado  ON Equipos(id_empleado);
CREATE INDEX idx_auditoria_fecha   ON Auditoria(fecha DESC);
CREATE INDEX idx_auditoria_usuario ON Auditoria(id_usuario);
CREATE INDEX idx_auditoria_fallos  ON Auditoria(tipo_evento, resultado, fecha DESC);
