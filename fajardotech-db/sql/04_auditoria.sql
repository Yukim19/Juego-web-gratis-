-- =====================================================================
-- Actividad 4 / Reto 4: auditoría inmutable con cadena de hashes
-- =====================================================================

-- Única puerta de entrada para escribir en Auditoria.
-- SECURITY DEFINER: se ejecuta con los privilegios del dueño, así los roles
-- normales no necesitan INSERT directo. search_path fijo evita secuestro.
CREATE OR REPLACE FUNCTION registrar_evento(
    p_id_usuario INT, p_username TEXT, p_tipo TEXT, p_accion TEXT,
    p_resultado TEXT, p_origen TEXT, p_detalle JSONB DEFAULT NULL)
RETURNS BIGINT
LANGUAGE plpgsql SECURITY DEFINER SET search_path = public, pg_temp AS $$
DECLARE
    v_prev BYTEA; v_id BIGINT; v_fecha TIMESTAMPTZ := clock_timestamp(); v_hash BYTEA;
BEGIN
    PERFORM pg_advisory_xact_lock(7001);   -- serializa para mantener la cadena en orden
    SELECT hash_registro INTO v_prev FROM Auditoria ORDER BY id_auditoria DESC LIMIT 1;
    INSERT INTO Auditoria (id_usuario, username_intento, tipo_evento, accion, resultado,
                           origen, db_usuario, detalle, fecha, hash_previo)
    VALUES (p_id_usuario, p_username, p_tipo, p_accion, p_resultado, p_origen,
            session_user, p_detalle, v_fecha, v_prev)
    RETURNING id_auditoria INTO v_id;
    v_hash := digest(
        COALESCE(v_prev, '\x00') ||
        convert_to(concat_ws('|', v_id, p_id_usuario, p_username, p_tipo, p_accion,
                             p_resultado, p_origen, session_user, p_detalle::text,
                             to_char(v_fecha AT TIME ZONE 'UTC','YYYY-MM-DD"T"HH24:MI:SS.US')), 'UTF8'),
        'sha256');
    -- el hash se coloca con un UPDATE permitido SOLO dentro de esta función
    PERFORM set_config('fajardotech.auditoria_sellado', 'on', true);
    UPDATE Auditoria SET hash_registro = v_hash WHERE id_auditoria = v_id;
    PERFORM set_config('fajardotech.auditoria_sellado', 'off', true);
    RETURN v_id;
END $$;

-- Bloquea UPDATE/DELETE/TRUNCATE (salvo el sellado interno del hash)
CREATE OR REPLACE FUNCTION auditoria_inmutable() RETURNS trigger
LANGUAGE plpgsql SET search_path = public, pg_temp AS $$
BEGIN
    IF TG_OP = 'UPDATE' AND current_setting('fajardotech.auditoria_sellado', true) = 'on'
       AND OLD.hash_registro IS NULL THEN
        RETURN NEW;
    END IF;
    RAISE EXCEPTION 'La tabla Auditoria es de solo-inserción (% bloqueado)', TG_OP
        USING ERRCODE = 'insufficient_privilege';
END $$;

CREATE TRIGGER trg_auditoria_row BEFORE UPDATE OR DELETE ON Auditoria
    FOR EACH ROW EXECUTE FUNCTION auditoria_inmutable();
CREATE TRIGGER trg_auditoria_trunc BEFORE TRUNCATE ON Auditoria
    FOR EACH STATEMENT EXECUTE FUNCTION auditoria_inmutable();

-- Verificación de integridad de la cadena (detecta ediciones hechas saltando el trigger)
CREATE OR REPLACE FUNCTION verificar_cadena_auditoria()
RETURNS TABLE (id_auditoria BIGINT, problema TEXT)
LANGUAGE plpgsql SECURITY DEFINER SET search_path = public, pg_temp AS $$
DECLARE r RECORD; v_prev BYTEA := NULL; v_calc BYTEA;
BEGIN
    FOR r IN SELECT * FROM Auditoria ORDER BY Auditoria.id_auditoria LOOP
        IF r.hash_previo IS DISTINCT FROM v_prev THEN
            id_auditoria := r.id_auditoria; problema := 'hash_previo no coincide (falta o alteró un registro)'; RETURN NEXT;
        END IF;
        v_calc := digest(
            COALESCE(r.hash_previo, '\x00') ||
            convert_to(concat_ws('|', r.id_auditoria, r.id_usuario, r.username_intento, r.tipo_evento,
                                 r.accion, r.resultado, r.origen, r.db_usuario, r.detalle::text,
                                 to_char(r.fecha AT TIME ZONE 'UTC','YYYY-MM-DD"T"HH24:MI:SS.US')), 'UTF8'),
            'sha256');
        IF r.hash_registro IS DISTINCT FROM v_calc THEN
            id_auditoria := r.id_auditoria; problema := 'contenido alterado'; RETURN NEXT;
        END IF;
        v_prev := r.hash_registro;
    END LOOP;
END $$;

-- Triggers que auditan cambios de datos automáticamente (quién, qué, antes/después)
CREATE OR REPLACE FUNCTION auditar_cambios() RETURNS trigger
LANGUAGE plpgsql SECURITY DEFINER SET search_path = public, pg_temp AS $$
DECLARE v_det JSONB;
BEGIN
    v_det := CASE TG_OP
        WHEN 'INSERT' THEN jsonb_build_object('nuevo', to_jsonb(NEW) - 'password_hash')
        WHEN 'UPDATE' THEN jsonb_build_object('antes', to_jsonb(OLD) - 'password_hash',
                                              'despues', to_jsonb(NEW) - 'password_hash')
        ELSE               jsonb_build_object('borrado', to_jsonb(OLD) - 'password_hash') END;
    PERFORM registrar_evento(NULL, NULL, 'CAMBIO_DATOS', TG_OP || ' ' || TG_TABLE_NAME,
                             'EXITO', inet_client_addr()::text, v_det);
    RETURN COALESCE(NEW, OLD);
END $$;

CREATE TRIGGER aud_empleados AFTER INSERT OR UPDATE OR DELETE ON Empleados
    FOR EACH ROW EXECUTE FUNCTION auditar_cambios();
CREATE TRIGGER aud_equipos AFTER INSERT OR UPDATE OR DELETE ON Equipos
    FOR EACH ROW EXECUTE FUNCTION auditar_cambios();
CREATE TRIGGER aud_departamentos AFTER INSERT OR UPDATE OR DELETE ON Departamentos
    FOR EACH ROW EXECUTE FUNCTION auditar_cambios();
CREATE TRIGGER aud_usuarios AFTER INSERT OR UPDATE OR DELETE ON Usuarios
    FOR EACH ROW EXECUTE FUNCTION auditar_cambios();

-- Permisos de las funciones (todo estaba revocado a PUBLIC)
GRANT EXECUTE ON FUNCTION registrar_evento(INT,TEXT,TEXT,TEXT,TEXT,TEXT,JSONB) TO app_auth;
GRANT EXECUTE ON FUNCTION verificar_cadena_auditoria() TO administrador;
-- Los triggers corren con privilegios del dueño; no requieren EXECUTE para los roles.
