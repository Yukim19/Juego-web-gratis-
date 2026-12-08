# FajardoTechDB – Práctica COMP2700 (PostgreSQL)

Contenido: `sql/` (esquema, datos, roles, auditoría), `app/` (Argon2id y login seguro),
`run_lab.py` (ejecuta todo y genera `evidencia/resultados_laboratorio.txt`), `docs/` (diagrama ER),
e `Informe_FajardoTechDB.pdf` / `.docx`.

## Requisitos
- PostgreSQL 14 o más nuevo (con `psql`, `pg_dump`, `pg_restore`). Se probó con la 16.
- Python 3.9+ y `pip install argon2-cffi psycopg2-binary`
- `openssl` (en Windows viene con Git for Windows: `C:\Program Files\Git\usr\bin`)

## Correr todo con un comando
`run_lab.py` **borra y recrea** las bases `fajardotech`, `fajardotech_restore` y `fajardotech_sqli`, y los roles
del laboratorio. Úsalo en una instalación de práctica, no en una con datos reales.

Variables de entorno: `DB_HOST` (def. `/tmp`), `DB_PORT` (def. `5433`), `DB_SUPERUSER` (def. `postgres`),
`DB_SUPERPASS` y `PG_BIN` (carpeta bin de PostgreSQL, solo si no lo encuentra solo).

Windows (PowerShell):
```
$env:DB_HOST="localhost"; $env:DB_PORT="5432"; $env:DB_SUPERPASS="tu_clave_de_postgres"
python run_lab.py
```
Mac / Linux:
```
DB_HOST=localhost DB_PORT=5432 DB_SUPERPASS=tu_clave python3 run_lab.py
```
Las contraseñas de las cuentas de prueba son solo de laboratorio. `evidencia/respaldos/.clave_lab.txt` es una
clave de laboratorio; en producción la clave va fuera del repositorio.
