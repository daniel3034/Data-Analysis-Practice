# Simulacro Python + pandas (15-20 min)

Objetivo: replicar análisis de negocio en Python como harías después de consultar SQL.

## Preparación
1. Crear un archivo `03_reto_python.py` (ya generado).
2. Ejecutarlo desde terminal con tu entorno activo.

## Reto
Completa el script para obtener:

1. `total_por_cliente`: total vendido por cliente (descendente).
2. `total_por_categoria`: total por categoría (descendente).
3. `ticket_promedio`: promedio de valor por venta.
4. `clientes_mayor_300`: clientes con total > 300.
5. `mes_top`: mes con mayor facturación.
6. `clasificacion`: columna `ALTA/MEDIA/BAJA` con la misma regla del SQL.

## Qué evalúan
- Limpieza y transformación de datos.
- Joins en pandas (`merge`).
- Agregaciones (`groupby`, `agg`).
- Legibilidad del código.

## Extra de entrevista
Al final imprime 3 conclusiones de negocio en texto simple.
