# FajardoTechDB – Práctica COMP2700 (PostgreSQL)

Contenido: `sql/` (esquema, datos, roles, auditoría), `app/` (Argon2id y login seguro),
`run_lab.py` (ejecuta todo y genera `evidencia/resultados_laboratorio.txt`), `docs/` (diagrama ER) e
`Informe_FajardoTechDB.docx`.

## Ejecutar (PostgreSQL 14+; aquí se usa un servidor de prueba en el socket /tmp, puerto 5433)
```
pip install argon2-cffi psycopg2-binary
python3 run_lab.py
```
Las contraseñas de las cuentas son solo de laboratorio. `evidencia/respaldos/.clave_lab.txt` es una clave de
laboratorio; en producción la clave va fuera del repositorio.
