from app import calcular_total, validar_pedido


# ===== TESTES DO CALCULAR TOTAL =====
def test_calcular_total_normal():
    assert calcular_total(2, 5) == 10


def test_calcular_total_zero():
    assert calcular_total(0, 10) == 0


# ===== TESTES DO VALIDAR PEDIDO =====
def test_validar_pedido_valido():
    assert validar_pedido("Salgado", 2, 5) == "Pedido válido"


def test_validar_pedido_item_vazio():
    assert validar_pedido("", 2, 5) == "Pedido inválido"


def test_validar_pedido_quantidade_invalida():
    assert validar_pedido("Suco", 0, 5) == "Pedido inválido"


# TESTE ERRADO PROPOSITAL (vai falhar)
def test_erro_proposital():
    assert calcular_total(2, 5) == 11  # errado de propósito


def test_valor_unitario_invalido():
    assert validar_pedido("Lanche", 1, 0) == "Pedido inválido"