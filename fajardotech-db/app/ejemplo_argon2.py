"""Reto 3: generar y verificar hashes Argon2id."""
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError
ph = PasswordHasher(time_cost=3, memory_cost=64*1024, parallelism=4)
h1 = ph.hash("MiClaveSegura123")
h2 = ph.hash("MiClaveSegura123")
print("Hash 1:", h1)
print("Hash 2:", h2)
print("¿Iguales? ->", h1 == h2, "(la sal aleatoria hace que cada hash sea distinto)")
print("Verificar correcta  :", ph.verify(h1, "MiClaveSegura123"))
try: ph.verify(h1, "otra-clave")
except VerifyMismatchError: print("Verificar incorrecta: rechazada (VerifyMismatchError)")
