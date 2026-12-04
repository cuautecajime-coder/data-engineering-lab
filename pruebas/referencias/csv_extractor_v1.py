import csv
import logging
from pathlib import Path 

logger = logging.getLogger(__name__)

def validate_file(file_path: Path) -> None:
    """Valida que la ruta exista y sea un archivo"""
    if not file_path.exists():
        raise FileNotFoundError(f"El archivo {file_path} no existe")
    if not file_path.is_file():
        raise ValueError(f"La ruta no corresponde a un archivo: {file_path}")


def validate_columns(
        actual_columns: list[str],
        required_columns: list[str]
) -> None:
    """Valida estrictamente la estructura del archivo"""
    missing_columns = []
    unexpected_columns = []
    duplicated_columns = []

    for column in required_columns:
        if column not in actual_columns:
            missing_columns.append(column)

    for column in actual_columns:
        if column not in required_columns:
            unexpected_columns.append(column)

    for column in actual_columns:
        if actual_columns.count(column) > 1:
            if column not in duplicated_columns:
                duplicated_columns.append(column)

    if missing_columns or unexpected_columns or duplicated_columns:
        error_messages = ["El archivo no cumple con el contrato estructural:"]
        
        if missing_columns:
            error_messages.append(f"Columnas faltantes: {missing_columns}")
        if unexpected_columns:
            error_messages.append(f"Columnas inesperadas: {unexpected_columns}")
        if duplicated_columns:
            error_messages.append(f"Columnas duplicadas: {duplicated_columns}")
            
        raise ValueError("\n".join(error_messages))


def extract_csv(
        file_path: Path,
        required_columns: list[str],
) -> list[dict[str, str]]:
    """
    Extrae registros despues de validar
    la estructura de CSV
    """
    logger.info("Iniciando extraccion del archivo: %s", file_path.name)

    validate_file(file_path)

    logger.info("Archivo localizado correctamente: %s", file_path.name)

    with open(
        file_path,
        mode="r",
        encoding="utf-8-sig",
        newline="",
    ) as csv_file:

        reader = csv.DictReader(csv_file)
        actual_columns = reader.fieldnames

        if actual_columns is None:
            raise ValueError("El archivo CSV no tiene encabezados"
            )

        actual_columns = []

        for column in reader.fieldnames:
            actual_columns.append(
                column.strip()
            )

        validate_columns(actual_columns, 
                         required_columns)

        logger.info(
            "contrato estructural validado correctamente"
       )

        records = list(reader)

        logger.info(
            "Registros extraidos : %s" len (records)
        )

        return records
    