"""Autenticación segura: Argon2id + consultas parametrizadas + auditoría (Retos 3, 4 y 5)."""
import psycopg2
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError, InvalidHashError

# Parámetros Argon2id (OWASP: m>=19 MiB, t>=2, p=1). Aquí 64 MiB, t=3, p=4.
PH = PasswordHasher(time_cost=3, memory_cost=64 * 1024, parallelism=4, hash_len=32, salt_len=16)
# La sal aleatoria de 16 bytes la genera la librería con os.urandom en cada hash.
HASH_FALSO = PH.hash("contraseña-inexistente")   # para igualar tiempos si el usuario no existe
MAX_INTENTOS, BLOQUEO_MIN = 5, 15


HOST, PORT = "/tmp", 5433   # run_lab.py los reemplaza según DB_HOST / DB_PORT


def conectar(dbname="fajardotech", user="app_login", password="Lab-App-2026!"):
    return psycopg2.connect(host=HOST, port=PORT, dbname=dbname, user=user, password=password)


def politica_contrasena(pw: str):
    if len(pw) < 12 or pw.lower() == pw or pw.upper() == pw or not any(c.isdigit() for c in pw):
        raise ValueError("Contraseña débil: mínimo 12 caracteres, mayúsculas, minúsculas y números")


def crear_usuario(conn, id_empleado, username, password, rol):
    politica_contrasena(password)
    with conn, conn.cursor() as cur:
        cur.execute(
            "INSERT INTO Usuarios (id_empleado, username, password_hash, rol) "
            "VALUES (%s, %s, %s, %s) RETURNING id_usuario",
            (id_empleado, username, PH.hash(password), rol))
        return cur.fetchone()[0]


def _evento(cur, id_usuario, username, tipo, accion, resultado, origen, detalle=None):
    cur.execute("SELECT registrar_evento(%s,%s,%s,%s,%s,%s,%s::jsonb)",
                (id_usuario, username, tipo, accion, resultado, origen,
                 None if detalle is None else __import__("json").dumps(detalle)))


def iniciar_sesion(conn, username, password, origen="127.0.0.1"):
    """Devuelve (ok, motivo). Registra TODO intento, incluso con usuario inexistente."""
    with conn, conn.cursor() as cur:
        # Consulta PARAMETRIZADA: el driver envía username como dato, nunca como SQL
        cur.execute("SELECT id_usuario, password_hash, activo, "
                    "COALESCE(bloqueado_hasta > now(), false) FROM Usuarios WHERE username = %s",
                    (username,))
        fila = cur.fetchone()
        if fila is None:
            try: PH.verify(HASH_FALSO, password)      # costo de tiempo similar
            except Exception: pass
            _evento(cur, None, username, "LOGIN", "INICIO_SESION_FALLIDO", "FALLO", origen,
                    {"motivo": "usuario_inexistente"})
            return False, "Credenciales inválidas"     # mensaje genérico (no revela si existe)
        uid, pw_hash, activo, bloqueado = fila
        if bloqueado or not activo:
            _evento(cur, uid, username, "LOGIN", "INICIO_SESION_RECHAZADO", "FALLO", origen,
                    {"motivo": "bloqueado" if bloqueado else "inactivo"})
            return False, "Credenciales inválidas"
        try:
            PH.verify(pw_hash, password)
        except (VerifyMismatchError, InvalidHashError):
            cur.execute("UPDATE Usuarios SET intentos_fallidos = intentos_fallidos + 1, "
                        "bloqueado_hasta = CASE WHEN intentos_fallidos + 1 >= %s "
                        "THEN now() + make_interval(mins => %s) END WHERE id_usuario = %s "
                        "RETURNING intentos_fallidos", (MAX_INTENTOS, BLOQUEO_MIN, uid))
            n = cur.fetchone()[0]
            _evento(cur, uid, username, "LOGIN", "INICIO_SESION_FALLIDO", "FALLO", origen,
                    {"motivo": "contrasena_incorrecta", "intentos": n})
            return False, "Credenciales inválidas"
        if PH.check_needs_rehash(pw_hash):            # actualiza el hash si subimos parámetros
            cur.execute("UPDATE Usuarios SET password_hash=%s WHERE id_usuario=%s", (PH.hash(password), uid))
        cur.execute("UPDATE Usuarios SET intentos_fallidos = 0, bloqueado_hasta = NULL WHERE id_usuario=%s", (uid,))
        _evento(cur, uid, username, "LOGIN", "INICIO_SESION_EXITOSO", "EXITO", origen)
        return True, "OK"
