from frete import calcular_frete

def test_peso_zero_deve_retornar_zero():
    assert calcular_frete(0) == 0

def test_peso_ate_1kg_deve_retornar_5():
    assert calcular_frete(1.0) == 5.00

def test_peso_entre_1_e_5kg_deve_retornar_10():
    assert calcular_frete(1.01) == 10.00
    assert calcular_frete(5.0) == 10.00

def test_peso_acima_de_5kg_deve_retornar_18():
    assert calcular_frete(5.01) == 18.00

