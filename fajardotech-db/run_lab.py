#!/usr/bin/env python3
"""Ejecuta TODO el laboratorio FajardoTechDB y guarda la evidencia en evidencia/.
Configuración por variables de entorno (ver README.md):
  DB_HOST (def. /tmp)  DB_PORT (def. 5433)  DB_SUPERUSER (def. postgres)
  DB_SUPERPASS (contraseña del superusuario)  PG_BIN (carpeta con psql, pg_dump, pg_restore)"""
import os, subprocess, sys, json, hashlib
import psycopg2
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "app"))
import auth

ROOT = os.path.dirname(os.path.abspath(__file__))
EV = os.path.join(ROOT, "evidencia"); os.makedirs(EV, exist_ok=True)
import glob, shutil
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")   # Windows: evita errores con acentos y ✔
HOST = os.environ.get("DB_HOST", "/tmp")
PORT = os.environ.get("DB_PORT", "5433")
SUPER = os.environ.get("DB_SUPERUSER", "postgres")
SUPERPASS = os.environ.get("DB_SUPERPASS")
PG = dict(host=HOST, port=int(PORT))
auth.HOST, auth.PORT = HOST, int(PORT)

def _buscar_bin():
    if os.environ.get("PG_BIN"): return os.environ["PG_BIN"]
    ruta = shutil.which("psql")
    if ruta: return os.path.dirname(ruta)
    for patron in ("/usr/lib/postgresql/*/bin", "C:/Program Files/PostgreSQL/*/bin", "/opt/homebrew/opt/postgresql@*/bin", "/usr/local/opt/postgresql@*/bin"):
        c = sorted(glob.glob(patron))
        if c: return c[-1]
    sys.exit("No encuentro psql. Define PG_BIN con la carpeta bin de PostgreSQL (ver README).")
BIN = _buscar_bin()
EXE = ".exe" if os.name == "nt" else ""
OPENSSL = shutil.which("openssl") or next(iter(glob.glob("C:/Program Files/Git/usr/bin/openssl.exe")), None)
if not OPENSSL:
    sys.exit("No encuentro openssl. En Windows viene con Git (C:/Program Files/Git/usr/bin) o instálalo.")
ENV_BASE = dict(os.environ, PGCLIENTENCODING="UTF8")
def run(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", **kw)
LOG = []

def out(s=""):
    print(s); LOG.append(s)

def titulo(s):
    out("\n" + "=" * 70); out(s); out("=" * 70)

def psql(db, sql=None, file=None, user=None, pw=None):
    user = user or SUPER; pw = pw or (SUPERPASS if user == SUPER else None)
    cmd = [os.path.join(BIN, "psql" + EXE), "-h", HOST, "-p", PORT, "-U", user, "-d", db, "-X", "-v", "ON_ERROR_STOP=1"]
    cmd += ["-f", file] if file else ["-c", sql]
    env = dict(ENV_BASE, **({"PGPASSWORD": pw} if pw else {}))
    r = run(cmd, env=env)
    return r.stdout + r.stderr

def tryexec(user, pw, sql, params=None, commit=False):
    """Ejecuta SQL como un usuario concreto y devuelve (ok, mensaje).
    Por defecto hace ROLLBACK para que las pruebas no modifiquen los datos."""
    c = psycopg2.connect(dbname="fajardotech", user=user, password=pw, **PG)
    try:
        with c.cursor() as cur:
            cur.execute(sql, params)
            res = cur.fetchall() if cur.description else f"{cur.rowcount} fila(s)"
        c.commit() if commit else c.rollback()
        return True, res
    except psycopg2.Error as e:
        return False, e.pgerror.strip().splitlines()[0]
    finally:
        c.close()

def reiniciar():
    for db in ("fajardotech", "fajardotech_restore", "fajardotech_sqli"):
        psql("postgres", f"DROP DATABASE IF EXISTS {db} WITH (FORCE)")
    for r in ("admin_ana","analista_luis","consulta_maria","app_login","usuario_respaldo",
              "administrador","analista","consulta","app_auth","rol_respaldo"):
        psql("postgres", f"DROP ROLE IF EXISTS {r}")
    psql("postgres", "CREATE DATABASE fajardotech")

# ---------------------------------------------------------------- Actividad 1 / Reto 1
reiniciar()
titulo("ACTIVIDAD 1 - Crear tablas")
out(psql("fajardotech", file=f"{ROOT}/sql/01_esquema.sql"))
out(psql("fajardotech", "\\dt"))
titulo("RETO 1 - Datos de prueba + JOIN")
out(psql("fajardotech", file=f"{ROOT}/sql/02_datos_y_join.sql"))
out(psql("fajardotech", file=f"{ROOT}/sql/reto1_join.sql"))

# ---------------------------------------------------------------- Actividad 2 / Reto 2
titulo("ACTIVIDAD 2 - RBAC (roles y permisos) + auditoría")
out(psql("fajardotech", file=f"{ROOT}/sql/03_roles_rbac.sql"))
out(psql("fajardotech", file=f"{ROOT}/sql/04_auditoria.sql"))
out(psql("fajardotech", "SELECT grantee, table_name, string_agg(privilege_type, ', ' ORDER BY privilege_type) AS permisos "
        "FROM information_schema.role_table_grants WHERE table_schema='public' AND grantee IN "
        "('administrador','analista','consulta','app_auth') GROUP BY 1,2 ORDER BY 2,1;"))

titulo("RETO 2 - Pruebas de permisos con cuentas reales")
cuentas = {"admin_ana": "Lab-Admin-2026!", "analista_luis": "Lab-Analista-2026!", "consulta_maria": "Lab-Consulta-2026!"}
pruebas = [
    ("SELECT empleados",       "SELECT count(*) FROM Empleados"),
    ("INSERT departamento",    "INSERT INTO Departamentos (nombre) VALUES (%s)"),
    ("UPDATE empleado",        "UPDATE Empleados SET nombre = nombre WHERE id_empleado = 1"),
    ("DELETE equipo",          "DELETE FROM Equipos WHERE id_equipo = 5"),
    ("DELETE empleado (1)",    "DELETE FROM Empleados WHERE id_empleado = 4"),
    ("SELECT password_hash",   "SELECT password_hash FROM Usuarios"),
    ("SELECT Auditoria",       "SELECT count(*) FROM Auditoria"),
    ("UPDATE Auditoria",       "UPDATE Auditoria SET accion='X'"),
    ("DELETE Auditoria",       "DELETE FROM Auditoria"),
]
filas = [("Prueba",) + tuple(cuentas)]
for nombre, sql in pruebas:
    fila = [nombre]
    for u, p in cuentas.items():
        params = (f"Depto-{u}",) if "%s" in sql else None
        ok, msg = tryexec(u, p, sql, params)
        fila.append("PERMITIDO" if ok else "DENEGADO")
        if nombre == "DELETE empleado (1)" and u == "consulta_maria":
            out(f"  >> consulta_maria intentó eliminar un empleado: {msg}")
    filas.append(tuple(fila))
w = [max(len(f[i]) for f in filas) for i in range(4)]
for f in filas:
    out("  " + " | ".join(c.ljust(w[i]) for i, c in enumerate(f)))
out("  (Cada prueba se ejecuta y se revierte con ROLLBACK para no alterar los datos.)")
ok, msg = tryexec("admin_ana", cuentas["admin_ana"], "DELETE FROM Empleados WHERE id_empleado = 1")
out(f"  Integridad referencial: admin_ana borrar empleado 1 (tiene equipos) -> {'PERMITIDO' if ok else 'DENEGADO: ' + msg}")
ok, msg = tryexec("admin_ana", cuentas["admin_ana"], "DELETE FROM Departamentos WHERE id_departamento = 1")
out(f"  Integridad referencial: admin_ana borrar depto 1 (tiene empleados)  -> {'PERMITIDO' if ok else 'DENEGADO: ' + msg}")

# ---------------------------------------------------------------- Actividad 3 / Reto 3
titulo("ACTIVIDAD 3 / RETO 3 - Contraseñas con Argon2id")
out(run([sys.executable, f"{ROOT}/app/ejemplo_argon2.py"], env=dict(ENV_BASE, PYTHONIOENCODING="utf-8")).stdout)
conn = auth.conectar()
for idemp, user, pw, rol in [(1, "ana.rivera", "Rivera-Segura-2026", "admin"),
                             (2, "luis.ortiz", "Ortiz-Segura-2026", "analista"),
                             (3, "maria.colon", "Colon-Segura-2026", "consulta")]:
    auth.crear_usuario(conn, idemp, user, pw, rol)
try: auth.crear_usuario(conn, 4, "carlos.vega", "123456", "consulta")
except ValueError as e: out(f"Política de contraseña rechazó '123456': {e}")
out("Contenido de la columna password_hash (nunca texto plano):")
out(psql("fajardotech", "SELECT username, left(password_hash, 60)||'...' AS password_hash FROM Usuarios ORDER BY 1;"))

# ---------------------------------------------------------------- Actividad 4 / Reto 4
titulo("ACTIVIDAD 4 / RETO 4 - Auditoría (incluye intentos fallidos)")
out(f"  ana.rivera, clave correcta   -> {auth.iniciar_sesion(conn, 'ana.rivera', 'Rivera-Segura-2026', '10.0.0.5')}")
out(f"  ana.rivera, clave incorrecta -> {auth.iniciar_sesion(conn, 'ana.rivera', 'mala', '203.0.113.9')}")
out(f"  usuario INEXISTENTE 'hacker' -> {auth.iniciar_sesion(conn, 'hacker', 'x', '198.51.100.7')}")
for i in range(5):
    auth.iniciar_sesion(conn, "luis.ortiz", "fuerza-bruta-%d" % i, "198.51.100.7")
out(f"  luis.ortiz tras 5 fallos y clave CORRECTA -> {auth.iniciar_sesion(conn, 'luis.ortiz', 'Ortiz-Segura-2026')}  (cuenta bloqueada 15 min)")
out(psql("fajardotech", "SELECT id_auditoria AS id, id_usuario AS uid, username_intento AS intento, accion, resultado, origen, detalle->>'motivo' AS motivo "
        "FROM Auditoria WHERE tipo_evento='LOGIN' ORDER BY id_auditoria;"))
out("Prueba de inmutabilidad (como administrador de la BD y como admin_ana):")
for u, p in [("admin_ana", cuentas["admin_ana"])]:
    for sql in ("UPDATE Auditoria SET resultado='EXITO' WHERE resultado='FALLO'", "DELETE FROM Auditoria", "TRUNCATE Auditoria"):
        ok, msg = tryexec(u, p, sql); out(f"  {u}: {sql[:45]:45} -> {'PERMITIDO' if ok else 'DENEGADO: '+msg}")
out("  superusuario UPDATE -> " + psql("fajardotech", "UPDATE Auditoria SET resultado='EXITO' WHERE id_auditoria=13;").strip().splitlines()[0])
out("Verificación de cadena de hashes (vacía = sin manipulación):")
out(psql("fajardotech", "SELECT * FROM verificar_cadena_auditoria();"))
out("Simulación de atacante con acceso a disco que desactiva el trigger y altera un registro:")
out("  " + psql("fajardotech", "ALTER TABLE Auditoria DISABLE TRIGGER trg_auditoria_row; "
        "UPDATE Auditoria SET resultado='EXITO' WHERE id_auditoria=13; ALTER TABLE Auditoria ENABLE TRIGGER trg_auditoria_row;").replace("\n", " | "))
out(psql("fajardotech", "SELECT * FROM verificar_cadena_auditoria();"))
out("  -> La cadena detecta el registro 13 alterado (un FALLO convertido en EXITO) (evidencia forense).")
out("Auditoría de cambios de datos (triggers):")
tryexec("analista_luis", cuentas["analista_luis"], "UPDATE Empleados SET email='ana.rivera2@fajardotech.example' WHERE id_empleado=1", commit=True)
out(psql("fajardotech", "SELECT id_auditoria AS id, db_usuario, accion, detalle->'antes'->>'email' AS antes, detalle->'despues'->>'email' AS despues "
        "FROM Auditoria WHERE accion='UPDATE empleados' ORDER BY 1 DESC LIMIT 1;"))

# ---------------------------------------------------------------- Actividad 5 / Reto 5
titulo("ACTIVIDAD 5 / RETO 5 - SQL Injection (código vulnerable vs. parametrizado)")
def vulnerable(c, username):
    cur = c.cursor()
    q = "SELECT username, rol FROM Usuarios WHERE username = '" + username + "'"
    cur.execute(q); return q, cur.fetchall()
def seguro(c, username):
    cur = c.cursor()
    cur.execute("SELECT username, rol FROM Usuarios WHERE username = %s", (username,))
    return cur.query.decode(), cur.fetchall()
c = psycopg2.connect(dbname="fajardotech", user=SUPER, password=SUPERPASS, **PG)
entradas = ["ana.rivera", "' OR '1'='1", "x' UNION SELECT username, password_hash FROM Usuarios --", "O'Brien"]
for e in entradas:
    out(f"\nEntrada: {e!r}")
    try:
        q, r = vulnerable(c, e); out(f"  VULNERABLE -> SQL: {q}\n               filas devueltas: {len(r)} {r if len(r)>1 else ''}"[:600])
    except psycopg2.Error as ex:
        c.rollback(); out(f"  VULNERABLE -> ERROR de sintaxis (el usuario rompió la consulta): {ex.pgerror.splitlines()[0]}")
    q, r = seguro(c, e); out(f"  SEGURA     -> SQL enviado: {q}\n               filas devueltas: {len(r)}")
out("\nEntrada destructiva en consulta vulnerable (dentro de una transacción que se revierte):")
cur = c.cursor()
cur.execute("SELECT username FROM Usuarios WHERE username = 'x'; DROP TABLE Equipos; --'")
cur.execute("SELECT to_regclass('equipos')"); out(f"  Tras inyectar '; DROP TABLE Equipos; --  -> to_regclass('equipos') = {cur.fetchone()[0]}  (¡la tabla desapareció!)")
c.rollback()
cur.execute("SELECT to_regclass('equipos')"); out(f"  Tras ROLLBACK de laboratorio             -> to_regclass('equipos') = {cur.fetchone()[0]}")
c.close()
out("Defensa en profundidad: aun con inyección, 'consulta_maria' no puede borrar nada:")
ok, msg = tryexec("consulta_maria", cuentas["consulta_maria"], "SELECT 1; DROP TABLE Equipos"); out(f"  -> {'PERMITIDO' if ok else 'DENEGADO: '+msg}")

# ---------------------------------------------------------------- Actividad 6 / Reto 6
titulo("ACTIVIDAD 6 / RETO 6 - Respaldo cifrado y restauración")
bdir = os.path.join(EV, "respaldos"); os.makedirs(bdir, exist_ok=True)
bk = f"{bdir}/fajardotech.backup"
env = dict(ENV_BASE, PGPASSWORD="Lab-Backup-2026!")
r = run([os.path.join(BIN, "pg_dump" + EXE), "-h", HOST, "-p", PORT, "-U", "usuario_respaldo", "-F", "c", "-f", bk, "fajardotech"], env=env)
out(f"pg_dump (usuario_respaldo, solo lectura): código {r.returncode} {r.stderr.strip()}  tamaño={os.path.getsize(bk)} bytes")
sha = hashlib.sha256(open(bk, "rb").read()).hexdigest()
open(bk + ".sha256", "w").write(f"{sha}  fajardotech.backup\n")
clave = os.path.join(bdir, ".clave_lab.txt"); open(clave, "w").write("clave-de-laboratorio-NO-usar-en-produccion\n")
subprocess.run([OPENSSL, "enc", "-aes-256-cbc", "-pbkdf2", "-iter", "200000", "-salt", "-in", bk, "-out", bk + ".enc", "-pass", f"file:{clave}"], check=True)
os.remove(bk)   # el archivo sin cifrar se elimina; solo queda el cifrado
out(f"Cifrado AES-256 -> {os.path.basename(bk)}.enc ({os.path.getsize(bk + '.enc')} bytes), SHA-256 original: {sha[:32]}...")
out("Prueba de restauración: descifrar -> verificar hash -> pg_restore en BD de prueba")
subprocess.run([OPENSSL, "enc", "-d", "-aes-256-cbc", "-pbkdf2", "-iter", "200000", "-in", bk + ".enc", "-out", bk, "-pass", f"file:{clave}"], check=True)
assert hashlib.sha256(open(bk, "rb").read()).hexdigest() == sha; out("  Integridad del respaldo: SHA-256 coincide ✔")
psql("postgres", "CREATE DATABASE fajardotech_restore")
r = run([os.path.join(BIN, "pg_restore" + EXE), "-h", HOST, "-p", PORT, "-U", SUPER, "-d", "fajardotech_restore", "--no-owner", bk], env=dict(ENV_BASE, **({"PGPASSWORD": SUPERPASS} if SUPERPASS else {})))
out(f"  pg_restore código {r.returncode} {r.stderr.strip()[:200]}")
os.remove(bk)
cuenta = "SELECT 'departamentos' t, count(*) FROM Departamentos UNION ALL SELECT 'empleados', count(*) FROM Empleados UNION ALL SELECT 'equipos', count(*) FROM Equipos UNION ALL SELECT 'usuarios', count(*) FROM Usuarios UNION ALL SELECT 'auditoria', count(*) FROM Auditoria"
for db in ("fajardotech", "fajardotech_restore"):
    out(f"Conteos en {db}:"); out(psql(db, cuenta))
chk = "SELECT md5(string_agg(t::text, '' ORDER BY id_empleado)) FROM Empleados t"
a = psql("fajardotech", chk).splitlines()[2].strip(); b = psql("fajardotech_restore", chk).splitlines()[2].strip()
out(f"MD5 de contenido Empleados  original={a}  restaurada={b}  -> {'IGUALES ✔' if a == b else 'DIFERENTES ✘'}")
out("Cadena de auditoría en la BD restaurada (se espera 1 problema: el registro 13 que alteramos a propósito):")
out(psql("fajardotech_restore", "SELECT * FROM verificar_cadena_auditoria();"))

# ---------------------------------------------------------------- Sección 6
titulo("SECCIÓN 6 - Simulación de incidentes (respuestas)")
for n, (inc, ctrl) in enumerate([
    ("Empleado intenta eliminar registros con cuenta de consulta", "Control de acceso RBAC"),
    ("Atacante inyecta SQL por el formulario de búsqueda", "Consultas parametrizadas"),
    ("Se filtra la tabla Usuarios con hashes", "Utilizar Argon2id con sal aleatoria"),
    ("Un administrador modifica registros críticos; hay que investigar", "Revisar auditorías protegidas")], 1):
    out(f"  {n}. {inc}\n     -> {ctrl}")

open(f"{EV}/resultados_laboratorio.txt", "w", encoding="utf-8").write("\n".join(LOG) + "\n")
print("\nEvidencia guardada en evidencia/resultados_laboratorio.txt")
