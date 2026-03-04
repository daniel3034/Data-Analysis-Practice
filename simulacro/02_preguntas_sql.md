# Simulacro SQL (15-20 min)

## Preparación en DBeaver
1. Crear conexión SQLite (archivo local nuevo).
2. Abrir y ejecutar `01_dataset.sql`.
3. Validar que existan las tablas `clientes`, `productos`, `ventas`.

## Reto
Escribe las consultas en orden:

1. **Ventas totales por cliente** (nombre cliente + total vendido), orden descendente por total.
2. **Ventas por categoría** (Software/Servicio) usando `JOIN`.
3. **Ticket promedio por venta**: promedio de `cantidad * precio_unitario`.
4. **Clientes con total > 300** usando `GROUP BY` + `HAVING`.
5. **Mes con mayor facturación** usando `strftime('%Y-%m', fecha)` en SQLite.
6. **Clasificación de ventas** con `CASE WHEN`:
   - `ALTA` si el valor de la venta >= 200
   - `MEDIA` si >= 120 y < 200
   - `BAJA` en otro caso

## Bonus (si te alcanza)
7. Top 2 productos por ingresos totales.
8. Participación (%) por categoría sobre el total general.

## Checklist de calidad
- Evita `SELECT *`.
- Usa alias claros (`c`, `v`, `p`).
- Agrega `ROUND()` para presentación cuando aplique.
