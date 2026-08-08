# Practica de SQL - Sintaxis fundamental

Este repositorio contiene la practica de la unidad "Sintaxis SQL fundamental para consultar tablas".

## Escenario

Se simula una tabla `ventas_tecnologia` con columnas `id_venta`, `producto`, `categoria`,
`precio_unitario`, `cantidad`, `fecha` y `pais`. Se usa `sqlite3` (libreria estandar de
Python) para crear la tabla en memoria, cargar datos de ejemplo y ejecutar las consultas.

## Contenido del script `practica_sql.py`

1. **Seleccion simple**: productos y precios ordenados alfabeticamente.
2. **Filtrado critico**: ventas en Colombia con precio unitario mayor a 500.
3. **Busqueda de nulos**: registros donde falta la categoria.
4. **Agregacion**: ingresos totales (`cantidad * precio_unitario`) por categoria.
5. **HAVING**: categorias cuyos ingresos totales superan los $10,000.

## Como ejecutar

```bash
python practica_sql.py
```

No requiere instalar nada adicional; `sqlite3` viene incluido en Python.
