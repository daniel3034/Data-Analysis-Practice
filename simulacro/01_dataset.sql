-- Simulacro técnico: dataset SQL
-- Compatible con SQLite (DBeaver)

PRAGMA foreign_keys = ON;

DROP TABLE IF EXISTS ventas;
DROP TABLE IF EXISTS productos;
DROP TABLE IF EXISTS clientes;

CREATE TABLE clientes (
    cliente_id INTEGER PRIMARY KEY,
    nombre TEXT NOT NULL,
    ciudad TEXT NOT NULL,
    segmento TEXT NOT NULL
);

CREATE TABLE productos (
    producto_id INTEGER PRIMARY KEY,
    nombre_producto TEXT NOT NULL,
    categoria TEXT NOT NULL,
    precio_lista REAL NOT NULL
);

CREATE TABLE ventas (
    venta_id INTEGER PRIMARY KEY,
    fecha TEXT NOT NULL,
    cliente_id INTEGER NOT NULL,
    producto_id INTEGER NOT NULL,
    cantidad INTEGER NOT NULL,
    precio_unitario REAL NOT NULL,
    FOREIGN KEY (cliente_id) REFERENCES clientes(cliente_id),
    FOREIGN KEY (producto_id) REFERENCES productos(producto_id)
);

INSERT INTO clientes (cliente_id, nombre, ciudad, segmento) VALUES
(1, 'Ana', 'Bogotá', 'PyME'),
(2, 'Luis', 'Medellín', 'Enterprise'),
(3, 'Marta', 'Bogotá', 'PyME'),
(4, 'Carlos', 'Cali', 'Startup'),
(5, 'Sofía', 'Barranquilla', 'Enterprise');

INSERT INTO productos (producto_id, nombre_producto, categoria, precio_lista) VALUES
(101, 'Licencia BI Básica', 'Software', 120.0),
(102, 'Licencia BI Pro', 'Software', 250.0),
(103, 'Soporte Mensual', 'Servicio', 80.0),
(104, 'Capacitación SQL', 'Servicio', 150.0);

INSERT INTO ventas (venta_id, fecha, cliente_id, producto_id, cantidad, precio_unitario) VALUES
(1001, '2026-01-03', 1, 101, 2, 115.0),
(1002, '2026-01-05', 2, 102, 1, 245.0),
(1003, '2026-01-10', 3, 103, 3, 80.0),
(1004, '2026-01-11', 1, 104, 1, 150.0),
(1005, '2026-01-20', 4, 101, 1, 120.0),
(1006, '2026-02-02', 2, 103, 2, 78.0),
(1007, '2026-02-07', 5, 102, 2, 250.0),
(1008, '2026-02-09', 3, 104, 1, 145.0),
(1009, '2026-02-15', 1, 103, 2, 82.0),
(1010, '2026-02-18', 5, 101, 1, 118.0),
(1011, '2026-02-23', 2, 104, 1, 150.0),
(1012, '2026-02-28', 4, 103, 1, 80.0);
