-- Soluciones de referencia (simulacro SQL)

-- 1) Ventas totales por cliente
SELECT
    c.nombre,
    ROUND(SUM(v.cantidad * v.precio_unitario), 2) AS total_vendido
FROM ventas v
JOIN clientes c ON c.cliente_id = v.cliente_id
GROUP BY c.cliente_id, c.nombre
ORDER BY total_vendido DESC;

-- 2) Ventas por categoría
SELECT
    p.categoria,
    ROUND(SUM(v.cantidad * v.precio_unitario), 2) AS total_categoria
FROM ventas v
JOIN productos p ON p.producto_id = v.producto_id
GROUP BY p.categoria
ORDER BY total_categoria DESC;

-- 3) Ticket promedio por venta
SELECT ROUND(AVG(v.cantidad * v.precio_unitario), 2) AS ticket_promedio
FROM ventas v;

-- 4) Clientes con total > 300
SELECT
    c.nombre,
    ROUND(SUM(v.cantidad * v.precio_unitario), 2) AS total_vendido
FROM ventas v
JOIN clientes c ON c.cliente_id = v.cliente_id
GROUP BY c.cliente_id, c.nombre
HAVING SUM(v.cantidad * v.precio_unitario) > 300
ORDER BY total_vendido DESC;

-- 5) Mes con mayor facturación
SELECT
    strftime('%Y-%m', v.fecha) AS mes,
    ROUND(SUM(v.cantidad * v.precio_unitario), 2) AS total_mes
FROM ventas v
GROUP BY strftime('%Y-%m', v.fecha)
ORDER BY total_mes DESC
LIMIT 1;

-- 6) Clasificación de ventas
SELECT
    v.venta_id,
    ROUND(v.cantidad * v.precio_unitario, 2) AS valor_venta,
    CASE
        WHEN (v.cantidad * v.precio_unitario) >= 200 THEN 'ALTA'
        WHEN (v.cantidad * v.precio_unitario) >= 120 THEN 'MEDIA'
        ELSE 'BAJA'
    END AS clasificacion
FROM ventas v
ORDER BY v.venta_id;

-- 7) Bonus: Top 2 productos por ingresos
SELECT
    p.nombre_producto,
    ROUND(SUM(v.cantidad * v.precio_unitario), 2) AS ingresos
FROM ventas v
JOIN productos p ON p.producto_id = v.producto_id
GROUP BY p.producto_id, p.nombre_producto
ORDER BY ingresos DESC
LIMIT 2;

-- 8) Bonus: Participación por categoría
WITH total_categoria AS (
    SELECT
        p.categoria,
        SUM(v.cantidad * v.precio_unitario) AS total_cat
    FROM ventas v
    JOIN productos p ON p.producto_id = v.producto_id
    GROUP BY p.categoria
),
total_general AS (
    SELECT SUM(total_cat) AS total FROM total_categoria
)
SELECT
    tc.categoria,
    ROUND(tc.total_cat, 2) AS total_categoria,
    ROUND(100.0 * tc.total_cat / tg.total, 2) AS participacion_pct
FROM total_categoria tc
CROSS JOIN total_general tg
ORDER BY participacion_pct DESC;
