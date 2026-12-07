# Jenkins-python-app

Ejercicio U4_8 Agentes en Jenkins. Script en Python con funciones sobre los datos de IBM (Sample.Data.v3):

- `contar_organizaciones()` – cantidad de organizaciones en `Organization_v3.csv`.
- `contar_productos_inactivos()` – productos con estatus INACTIVE en `Product_v6.csv`.
- `total_compras(comprador)` – total de compras (`totalValue`) de un comprador (`buyer.organizationIdentifier`) en `Order_v3.csv`.

Ejecutar: `python operaciones.py` · Probar: `python -m pytest`

Pipeline ejecutado en el nodo Agente-python (contenedor Docker python-agent).
