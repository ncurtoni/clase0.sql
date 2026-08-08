"""
Practica de SQL fundamental para consultar tablas
Escenario: tabla ventas_tecnologia
Usamos sqlite3 (libreria estandar de Python) para crear una base
en memoria y ejecutar las consultas pedidas.
"""

import sqlite3

# ---------------------------------------------------------
# Configuracion: creacion de la tabla y datos de ejemplo
# ---------------------------------------------------------

conexion = sqlite3.connect(":memory:")  # base de datos temporal en memoria
cursor = conexion.cursor()

cursor.execute("""
CREATE TABLE ventas_tecnologia (
    id_venta INTEGER PRIMARY KEY,
    producto TEXT,
    categoria TEXT,
    precio_unitario REAL,
    cantidad INTEGER,
    fecha TEXT,
    pais TEXT
)
""")

datos_ejemplo = [
    (1, "Notebook Pro 15", "Computacion", 1200.0, 3, "2025-01-10", "Colombia"),
    (2, "Mouse Inalambrico", "Accesorios", 25.0, 50, "2025-01-11", "Argentina"),
    (3, "Monitor 27 pulgadas", "Computacion", 350.0, 8, "2025-01-12", "Colombia"),
    (4, "Teclado Mecanico", "Accesorios", 89.0, 20, "2025-01-13", "Mexico"),
    (5, "Auriculares Bluetooth", "Audio", 60.0, 15, "2025-01-14", "Colombia"),
    (6, "Smartwatch", None, 199.0, 10, "2025-01-15", "Chile"),
    (7, "Notebook Basica", "Computacion", 650.0, 5, "2025-01-16", "Colombia"),
    (8, "Parlante Portatil", "Audio", 45.0, 30, "2025-01-17", "Argentina"),
    (9, "Webcam HD", None, 40.0, 12, "2025-01-18", "Peru"),
    (10, "Tablet 10 pulgadas", "Computacion", 400.0, 7, "2025-01-19", "Colombia"),
]

cursor.executemany(
    "INSERT INTO ventas_tecnologia VALUES (?, ?, ?, ?, ?, ?, ?)",
    datos_ejemplo
)
conexion.commit()


def ejecutar_y_mostrar(titulo, consulta):
    """Ejecuta una consulta SQL y muestra el resultado de forma legible."""
    print(f"\n{titulo}")
    print("-" * len(titulo))
    cursor.execute(consulta)
    columnas = [descripcion[0] for descripcion in cursor.description]
    print(columnas)
    for fila in cursor.fetchall():
        print(fila)


# ---------------------------------------------------------
# Tarea 1: Seleccion Simple
# Pregunta de negocio: que productos vendemos y a que precio,
# ordenados alfabeticamente para revisar el catalogo.
# ---------------------------------------------------------

consulta_1 = """
SELECT producto, precio_unitario
FROM ventas_tecnologia
ORDER BY producto ASC;
"""
ejecutar_y_mostrar("Tarea 1: Productos y precios ordenados alfabeticamente", consulta_1)


# ---------------------------------------------------------
# Tarea 2: Filtrado Critico
# Pregunta de negocio: que ventas de alto valor tuvimos en
# Colombia (precio_unitario mayor a 500).
# ---------------------------------------------------------

consulta_2 = """
SELECT *
FROM ventas_tecnologia
WHERE pais = 'Colombia' AND precio_unitario > 500;
"""
ejecutar_y_mostrar("Tarea 2: Ventas en Colombia con precio unitario > 500", consulta_2)


# ---------------------------------------------------------
# Tarea 3: Busqueda de Nulos
# Pregunta de negocio: hay registros a los que el equipo de
# ingenieria olvido cargarles la categoria?
# ---------------------------------------------------------

consulta_3 = """
SELECT id_venta, producto, categoria
FROM ventas_tecnologia
WHERE categoria IS NULL;
"""
ejecutar_y_mostrar("Tarea 3: Registros con categoria faltante (NULL)", consulta_3)


# ---------------------------------------------------------
# Tarea 4: Analisis de Rendimiento (Agregacion)
# Pregunta de negocio: cuanto ingreso genero cada categoria
# en total (cantidad * precio_unitario)?
# ---------------------------------------------------------

consulta_4 = """
SELECT categoria, SUM(cantidad * precio_unitario) AS ingresos_totales
FROM ventas_tecnologia
GROUP BY categoria;
"""
ejecutar_y_mostrar("Tarea 4: Ingresos totales por categoria", consulta_4)


# ---------------------------------------------------------
# Tarea 5: Filtro de Elite (HAVING)
# Pregunta de negocio: que categorias son las mas rentables,
# es decir, generaron mas de 10000 en ingresos totales?
# ---------------------------------------------------------

consulta_5 = """
SELECT categoria, SUM(cantidad * precio_unitario) AS ingresos_totales
FROM ventas_tecnologia
GROUP BY categoria
HAVING SUM(cantidad * precio_unitario) > 10000;
"""
ejecutar_y_mostrar("Tarea 5: Categorias con ingresos totales mayores a 10000", consulta_5)


conexion.close()
