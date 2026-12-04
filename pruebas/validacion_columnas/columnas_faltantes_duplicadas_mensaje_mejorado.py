def validate_columns(
    acutal_columns: list[str],
    required_columns: list[str]
) -> None:
    # Convertimos a sets
    actual_set = set(acutal_columns)
    required_set = set(required_columns)

    missing_columns = required_set - actual_set

    seen_columns: set[str] = set()
    duplicated_columns: set[str] = set()

    for column in acutal_columns:
        if column in seen_columns:
            duplicated_columns.add(column)
        else:
            seen_columns.add(column)

    # TODO este bloque debe ir INDENTADO dentro de la función
    if missing_columns or duplicated_columns:
        message = "El archivo no cumple con el contrato estructural"

        if missing_columns:
            message += f"\nColumnas faltantes: {sorted(missing_columns)}"

        # Alineado al mismo nivel que 'if missing_columns:'
        if duplicated_columns:
            message += f"\nColumnas duplicadas: {sorted(duplicated_columns)}"

        # El raise va DENTRO del 'if', para que solo se lance si hay errores
        raise ValueError(message)


# ================================= CASO 1 =================================
print("================================ CASO 1 ===============================================================")

required_columns = [
    "venta_id",
    "fecha",
    "producto_id"
]

actual_columns = [
    "venta_id",
    "fecha",
    "producto_id"
]

# Pasar argumentos en el orden correcto: (actual, required)
validate_columns(actual_columns, required_columns)

print("Termina el caso - Estructura correcta")

# ================================= CASO 2 =================================
print("\n============================= CASO 2 =========================================")

actual_columns = [
    "venta_id",
    "fecha",
    "producto_id",
    "fecha" 
     "venta_id",# Ejemplo con duplicado para probar que funciona
]


validate_columns(actual_columns, required_columns)
print("Termina el caso")

print("\n============================= CASO 3 =========================================")
required_columns = ["venta_id", "fecha", "producto_id"]

actual_columns = [
    "fecha",
    "producto_id",    
]

validate_columns(actual_columns, required_columns)
print("Termina el caso")

print("\n============================= CASO 4 =========================================")

required_columns = ["venta_id", "fecha", "producto_id"]

actual_columns = [
    "fecha",
    "producto_id",
    "fecha"    
]

validate_columns(actual_columns, required_columns)
print("Termina el caso")


print("\n============================= CASO 5 =========================================")

required_columns = ["venta_id", "fecha", "producto_id"]

actual_columns = ["venta_id", "fecha", "producto_id", "cometarios"]

validate_columns(actual_columns, required_columns)
print("Termina el caso")