import pandas as pd

# ==============================
# PASO 0: Datos base
# ==============================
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

print("\nPASO 1) Explorar datos")
print("ventas shape:", ventas.shape)
print(ventas.head(3))

# ==============================
# PASO 1: Tipos y métricas base
# ==============================
ventas["fecha"] = pd.to_datetime(ventas["fecha"])
ventas["valor_venta"] = ventas["cantidad"] * ventas["precio_unitario"]
print("\nPASO 2) Crear columnas y tipos")
print(ventas[["venta_id", "fecha", "cantidad", "precio_unitario", "valor_venta"]].head(3))

# ==============================
# PASO 2: JOIN (merge) con clientes
# ==============================
ventas_clientes = ventas.merge(clientes, on="cliente_id", how="left")
print("\nPASO 3) Merge ventas + clientes")
print(ventas_clientes[["venta_id", "nombre", "segmento", "valor_venta"]].head(5))

# ==============================
# PASO 3: groupby total por cliente
# ==============================
total_por_cliente = (
    ventas_clientes
    .groupby(["cliente_id", "nombre"], as_index=False)["valor_venta"]
    .sum()
    .sort_values("valor_venta", ascending=False)
)
print("\nPASO 4) Total por cliente")
print(total_por_cliente)

# ==============================
# PASO 4: merge con productos + total por categoría
# ==============================
ventas_productos = ventas.merge(productos[["producto_id", "categoria"]], on="producto_id", how="left")
total_por_categoria = (
    ventas_productos
    .groupby("categoria", as_index=False)["valor_venta"]
    .sum()
    .sort_values("valor_venta", ascending=False)
)
print("\nPASO 5) Total por categoría")
print(total_por_categoria)

# ==============================
# PASO 5: filtros y agregados
# ==============================
clientes_mayor_300 = total_por_cliente[total_por_cliente["valor_venta"] > 300]
ticket_promedio = round(ventas["valor_venta"].mean(), 2)
print("\nPASO 6) Filtro y KPI")
print("Ticket promedio:", ticket_promedio)
print(clientes_mayor_300)

# ==============================
# PASO 6: tiempo (mes top)
# ==============================
ventas["mes"] = ventas["fecha"].dt.to_period("M").astype(str)
mes_top = (
    ventas
    .groupby("mes", as_index=False)["valor_venta"]
    .sum()
    .sort_values("valor_venta", ascending=False)
    .head(1)
)
print("\nPASO 7) Mes con mayor facturación")
print(mes_top)

# ==============================
# PASO 7: lógica de negocio (clasificación)
# ==============================
ventas["clasificacion"] = pd.cut(
    ventas["valor_venta"],
    bins=[-float("inf"), 120, 200, float("inf")],
    labels=["BAJA", "MEDIA", "ALTA"],
    right=False,
)
print("\nPASO 8) Clasificación de ventas")
print(ventas[["venta_id", "valor_venta", "clasificacion"]].head(8))

print("\nListo: este flujo reproduce lo que harías después de una consulta SQL.")
