-- Reto 1: 3 departamentos, 5 empleados, 5 equipos y consulta JOIN
INSERT INTO Departamentos (nombre) VALUES
 ('Tecnología'), ('Recursos Humanos'), ('Finanzas');

INSERT INTO Empleados (nombre, email, id_departamento) VALUES
 ('Ana Rivera',   'ana.rivera@fajardotech.example',   1),
 ('Luis Ortiz',   'luis.ortiz@fajardotech.example',   1),
 ('María Colón',  'maria.colon@fajardotech.example',  2),
 ('Carlos Vega',  'carlos.vega@fajardotech.example',  3),
 ('Sofía Torres', 'sofia.torres@fajardotech.example', 3);

INSERT INTO Equipos (id_empleado, tipo, numero_serie) VALUES
 (1, 'Laptop',  'SN-LT-0001'),
 (1, 'Monitor', 'SN-MN-0002'),
 (2, 'Laptop',  'SN-LT-0003'),
 (3, 'Laptop',  'SN-LT-0004'),
 (5, 'Tablet',  'SN-TB-0005');
