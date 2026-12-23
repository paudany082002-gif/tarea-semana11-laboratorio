import pytest
from src.soporte import ColaSoporte
@pytest.fixture
def cola() -> ColaSoporte:
    return ColaSoporte()

def test_agregar_ticket_vacio (cola) -> None:
    with pytest.raises(ValueError):
        cola.agregar_ticket("", "normal")

    with pytest.raises(ValueError):
        cola.agregar_ticket("   ", "alta")

def test_agregar_ticket_prioridad(cola) -> None:
    with pytest.raises(ValueError):
        cola.agregar_ticket("T-01", "baja")

def test_atender_siguiente(cola) -> None:
    with pytest.raises(IndexError):
        cola.atender_siguiente()

def test_pendientes_cuenta_tickets (cola) -> None:
    assert cola.pendientes() == 0
    cola.agregar_ticket("T-01", "normal")
    cola.agregar_ticket("T-02", "alta")
    assert cola.pendientes() == 2
    assert cola.atender_siguiente() == "T-02"
    assert cola.pendientes() == 1

def test_posicion_prioridad(cola) -> None:
    cola.agregar_ticket("N-1", "normal")
    cola.agregar_ticket("A-1", "alta")
    cola.agregar_ticket("N-2", "normal")
    cola.agregar_ticket("A-2", "alta")

    assert cola.atender_siguiente() == "A-2"
    assert cola.atender_siguiente() == "A-1"
    assert cola.atender_siguiente() == "N-1"
    assert cola.atender_siguiente() == "N-2"
    assert cola.pendientes() == 0

# Nombres: Paula Vela y Gabirela Caiza
