import pytest

from calculadora import calcular_total


def test_total_sem_desconto():
    itens = [(10.0, 2), (5.0, 1)]

    assert calcular_total(itens) == 25.0


def test_total_com_dez_por_cento_de_desconto():
    itens = [(100.0, 2), (50.0, 1)]

    assert calcular_total(itens, desconto_percentual=10) == 225.0


def test_desconto_invalido():
    with pytest.raises(ValueError):
        calcular_total([(100.0, 1)], desconto_percentual=110)


def test_entrega_express_e_cobrada_sem_cupom():
    itens = [(100.0, 1)]

    assert calcular_total(itens, entrega_express=20.0) == 120.0


def test_cupom_zera_entrega_quando_total_excede_limite():
    itens = [(100.0, 1)]

    assert calcular_total(itens, entrega_express=20.0, cupom="FRETEGRATIS") == 100.0


def test_cupom_zera_entrega_considerando_o_desconto_percentual():
    itens = [(60.0, 1)]

    total = calcular_total(
        itens, desconto_percentual=10, entrega_express=15.0, cupom="FRETEGRATIS"
    )

    assert total == 54.0


def test_cupom_nao_zera_entrega_quando_total_nao_excede_limite():
    itens = [(40.0, 1)]

    assert calcular_total(itens, entrega_express=10.0, cupom="FRETEGRATIS") == 50.0


def test_cupom_no_limite_exato_de_50_nao_zera_entrega():
    itens = [(50.0, 1)]

    assert calcular_total(itens, entrega_express=10.0, cupom="FRETEGRATIS") == 60.0


def test_cupom_nao_da_desconto_nos_produtos():
    itens = [(100.0, 1)]

    assert calcular_total(itens, cupom="FRETEGRATIS") == 100.0


def test_cupom_aceita_maiusculas_minusculas_e_espacos():
    itens = [(100.0, 1)]

    assert calcular_total(itens, entrega_express=20.0, cupom="  fretegratis  ") == 100.0


def test_cupom_invalido_levanta_erro():
    with pytest.raises(ValueError):
        calcular_total([(100.0, 1)], entrega_express=20.0, cupom="INEXISTENTE")


def test_entrega_express_negativa_levanta_erro():
    with pytest.raises(ValueError):
        calcular_total([(100.0, 1)], entrega_express=-5.0)
