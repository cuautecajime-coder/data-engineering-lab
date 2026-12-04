
def validate_columns (
        acutal_columns: list[str],
        required_columns: list[str]
) -> None:

    #guardamos en una variable el equivalente a 
    #un set la lista de actual_colums y required_columns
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

    if missing_columns:
        raise ValueError(f"Columnas obligatorias faltantes: {sorted(missing_columns)}")

    if duplicated_columns:
        raise ValueError(f"Columnas duplicadas: {sorted(duplicated_columns)}")

#===========================CASO 1==============================================================

required_columns = [
    "venta_id",
    "fecha",
    "producti_id",
]

actual_columns = [
    "venta_id",
     "fecha",
    "producti_id",
]

validate_columns(required_columns, actual_columns)

print("Estructura Correcta")

#===========================CASO 2==============================================================

actual_columns = [
    "venta_id",
     "fecha",
    "producti_id",
    "fecha",
]

print("Estructura Correcta")