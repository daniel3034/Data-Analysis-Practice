import pandas as pd

# Datos equivalentes al dataset SQL
clientes = pd.DataFrame([
    {"cliente_id": 1, "nombre": "Ana", "ciudad": "Bogotá", "segmento": "PyME"},
    {"cliente_id": 2, "nombre": "Luis", "ciudad": "Medellín", "segmento": "Enterprise"},
    {"cliente_id": 3, "nombre": "Marta", "ciudad": "Bogotá", "segmento": "PyME"},
    {"cliente_id": 4, "nombre": "Carlos", "ciudad": "Cali", "segmento": "Startup"},
    {"cliente_id": 5, "nombre": "Sofía", "ciudad": "Barranquilla", "segmento": "Enterprise"},
])

productos = pd.DataFrame([
    {"producto_id": 101, "nombre_producto": "Licencia BI Básica", "categoria": "Software", "precio_lista": 120.0},
    {"producto_id": 102, "nombre_producto": "Licencia BI Pro", "categoria": "Software", "precio_lista": 250.0},
    {"producto_id": 103, "nombre_producto": "Soporte Mensual", "categoria": "Servicio", "precio_lista": 80.0},
    {"producto_id": 104, "nombre_producto": "Capacitación SQL", "categoria": "Servicio", "precio_lista": 150.0},
])

ventas = pd.DataFrame([
    {"venta_id": 1001, "fecha": "2026-01-03", "cliente_id": 1, "producto_id": 101, "cantidad": 2, "precio_unitario": 115.0},
    {"venta_id": 1002, "fecha": "2026-01-05", "cliente_id": 2, "producto_id": 102, "cantidad": 1, "precio_unitario": 245.0},
    {"venta_id": 1003, "fecha": "2026-01-10", "cliente_id": 3, "producto_id": 103, "cantidad": 3, "precio_unitario": 80.0},
    {"venta_id": 1004, "fecha": "2026-01-11", "cliente_id": 1, "producto_id": 104, "cantidad": 1, "precio_unitario": 150.0},
    {"venta_id": 1005, "fecha": "2026-01-20", "cliente_id": 4, "producto_id": 101, "cantidad": 1, "precio_unitario": 120.0},
    {"venta_id": 1006, "fecha": "2026-02-02", "cliente_id": 2, "producto_id": 103, "cantidad": 2, "precio_unitario": 78.0},
    {"venta_id": 1007, "fecha": "2026-02-07", "cliente_id": 5, "producto_id": 102, "cantidad": 2, "precio_unitario": 250.0},
    {"venta_id": 1008, "fecha": "2026-02-09", "cliente_id": 3, "producto_id": 104, "cantidad": 1, "precio_unitario": 145.0},
    {"venta_id": 1009, "fecha": "2026-02-15", "cliente_id": 1, "producto_id": 103, "cantidad": 2, "precio_unitario": 82.0},
    {"venta_id": 1010, "fecha": "2026-02-18", "cliente_id": 5, "producto_id": 101, "cantidad": 1, "precio_unitario": 118.0},
    {"venta_id": 1011, "fecha": "2026-02-23", "cliente_id": 2, "producto_id": 104, "cantidad": 1, "precio_unitario": 150.0},
    {"venta_id": 1012, "fecha": "2026-02-28", "cliente_id": 4, "producto_id": 103, "cantidad": 1, "precio_unitario": 80.0},
])

ventas["fecha"] = pd.to_datetime(ventas["fecha"])
ventas["valor_venta"] = ventas["cantidad"] * ventas["precio_unitario"]

# 1) Total por cliente
base_cliente = ventas.merge(clientes, on="cliente_id", how="left")
total_por_cliente = (
    base_cliente.groupby(["cliente_id", "nombre"], as_index=False)["valor_venta"]
    .sum()
    .sort_values("valor_venta", ascending=False)
)

# 2) Total por categoría
base_categoria = ventas.merge(productos[["producto_id", "categoria"]], on="producto_id", how="left")
total_por_categoria = (
    base_categoria.groupby("categoria", as_index=False)["valor_venta"]
    .sum()
    .sort_values("valor_venta", ascending=False)
)

# 3) Ticket promedio
ticket_promedio = round(ventas["valor_venta"].mean(), 2)

# 4) Clientes con total > 300
clientes_mayor_300 = total_por_cliente[total_por_cliente["valor_venta"] > 300].copy()

# 5) Mes con mayor facturación
ventas["mes"] = ventas["fecha"].dt.to_period("M").astype(str)
mes_top = (
    ventas.groupby("mes", as_index=False)["valor_venta"]
    .sum()
    .sort_values("valor_venta", ascending=False)
    .head(1)
)

# 6) Clasificación de ventas
ventas["clasificacion"] = pd.cut(
    ventas["valor_venta"],
    bins=[-float("inf"), 120, 200, float("inf")],
    labels=["BAJA", "MEDIA", "ALTA"],
    right=False,
)

print("\n=== Total por cliente ===")
print(total_por_cliente)
print("\n=== Total por categoría ===")
print(total_por_categoria)
print("\n=== Ticket promedio ===")
print(ticket_promedio)
print("\n=== Clientes con total > 300 ===")
print(clientes_mayor_300)
print("\n=== Mes con mayor facturación ===")
print(mes_top)
print("\n=== Clasificación de ventas (muestra) ===")
print(ventas[["venta_id", "valor_venta", "clasificacion"]].head())

print("\n=== 3 conclusiones de negocio ===")
print("1) El segmento Enterprise aporta clientes con tickets altos y recurrentes.")
print("2) Software concentra mayor facturación total frente a Servicio.")
print("3) El mes con mayor ingreso permite planear campañas comerciales proactivas.")
