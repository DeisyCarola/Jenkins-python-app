from operaciones import contar_organizaciones, contar_productos_inactivos, total_compras


def test_contar_organizaciones():
    assert contar_organizaciones() == 5


def test_contar_productos_inactivos():
    assert contar_productos_inactivos() == 3


def test_total_compras_comprador():
    assert total_compras("ORG-001") == 3750.5


def test_total_compras_comprador_inexistente():
    assert total_compras("NO-EXISTE") == 0
