import pytest
from src.parqueadero import TarifadorParqueadero
@pytest.fixture
def tarifador() -> TarifadorParqueadero:
    return TarifadorParqueadero(tarifa_hora=2.0)

def test_tarifa_cero_o_negativa () -> None:
    with pytest.raises(ValueError):
        TarifadorParqueadero(tarifa_hora = -6)

def test_minutos_negativos(tarifador: TarifadorParqueadero) -> None:
    with pytest.raises(ValueError):
        tarifador.calcular_monto(-5)

def test_cortesia_hasta_15_minutos(tarifador: TarifadorParqueadero) -> None:
    assert tarifador.calcular_monto(0) == 0.0
    assert tarifador.calcular_monto(15) == 0.0

def test_cobro_por_fraccion_de_hora(tarifador: TarifadorParqueadero) -> None:
    assert tarifador.calcular_monto(16) == 2.0
    assert tarifador.calcular_monto(61) == 4.0

def test_descuento_estudiante(tarifador: TarifadorParqueadero) -> None:
    assert tarifador.calcular_monto(61, es_estudiante=True) == 3.2

#Nombre: Paula Vela y Gabriela Caiza