-- LEFT JOIN para que aparezcan también empleados sin equipos (Carlos Vega)
SELECT e.nombre AS empleado, d.nombre AS departamento,
       COALESCE(string_agg(q.tipo || ' (' || q.numero_serie || ')', ', ' ORDER BY q.id_equipo), '— sin equipos —') AS equipos
FROM Empleados e
JOIN Departamentos d ON d.id_departamento = e.id_departamento
LEFT JOIN Equipos q  ON q.id_empleado = e.id_empleado
GROUP BY e.id_empleado, e.nombre, d.nombre
ORDER BY e.id_empleado;
