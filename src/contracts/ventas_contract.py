"""
Contrato estructural de la fuente ventas.csv

Política del contrato:
El contrato será estricto:

- Falta una columna  -> ERROR
- Cuando aparece una línea desconocida -> ERROR
- Hay un encabezado duplicado -> ERROR

Los siguientes casos pueden pasar:
- fecha_invalida -> ABC
- Precio -> ABC
- cantidad_negativa 
- NULL
Porque son problemas de contenido, no de estructura
"""

REQUIRED_COLUMNS = [
    "venta_id",
    "linea_id",
    "fecha",
    "cliente_id",
    "producto_id",
    "sucursal_id",
    "cantidad",
    "precio_unitario",
    "descuento_pct",
]

# El contrato define "qué esperamos" mientras el extractor define "cómo leemos el csv"