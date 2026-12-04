"""
Pensar en un set como una coleccion donde:

- no importa el orden 
- no permite elementos duplicados
- es muy util para respinder pregubnta
  de pertenecia; esta esto?, Que falta?, que sobra?
"""

columns = ["Ventas_id, "fecha", "producto_id", "fecha]

print(columns)  
print(set(columns))  

#
# Ejercicio parecido a lo trabajado en el extractor
#

required_columns = [
    "Ventas_id", 
    "fecha", 
    "producto_id"
]

actual_columns = [
    "Ventas_id", 
    "producto_id", 
]

required_set = set(required_columns)
actual_set = set(actual_columns)

print(required_set)
print(actual_set)

print(required_set - actual_set)
print(actual_set - required_set)

actual_columns = [
    "Ventas_id",  
    "fecha", 
    "producto_id",
    "comentario"
]

actual_set = (actual_columns)

print (required_set - actual_columns)
print (actual_set - required_set)

missing_columns = required_set - actual_set
print (missing_columns)


# no se encuentran columnas faltantes
missing_columns = required_set - actual_set
print (missing_columns)

#Se encunetra una columna faltante
actual_columns = [
    "Ventas_id",  
    "fecha", 
    "producto_id",
    "comentario"
]

actual_set = (actual_columns)

# columnas extras
actual_columns = [
    "Ventas_id",  
    "fecha", 
    "producto_id",
    "comentario"
]

actual_set = (actual_columns)
extra_column = actual_set - required_set