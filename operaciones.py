"""Funciones para analizar los datos de ejemplo de IBM (Sample.Data.v3)."""
import csv
import os

CARPETA_DATOS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")


def _leer_csv(nombre_archivo):
    ruta = os.path.join(CARPETA_DATOS, nombre_archivo)
    with open(ruta, newline="", encoding="utf-8-sig") as archivo:
        return list(csv.DictReader(archivo))


def contar_organizaciones(archivo="Organization_v3.csv"):
    """Regresa la cantidad de organizaciones registradas."""
    return len(_leer_csv(archivo))


def contar_productos_inactivos(archivo="Product_v6.csv"):
    """Regresa la cantidad de productos con estatus INACTIVE."""
    return sum(1 for fila in _leer_csv(archivo)
               if fila["status"].strip().upper() == "INACTIVE")


def total_compras(comprador, archivo="Order_v3.csv"):
    """Regresa el total de compras (totalValue) de un comprador."""
    total = 0.0
    for fila in _leer_csv(archivo):
        if fila["buyer.organizationIdentifier"].strip() == comprador:
            total += float(fila["totalValue"] or 0)
    return round(total, 2)


if __name__ == "__main__":
    print("Cantidad de organizaciones:", contar_organizaciones())
    print("Productos INACTIVE:", contar_productos_inactivos())
    for comprador in ("ORG-001", "ORG-002", "ORG-003"):
        print(f"Total de compras de {comprador}:", total_compras(comprador))
