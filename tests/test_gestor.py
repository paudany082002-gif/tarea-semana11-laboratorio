import pytest
from src.equipo import Equipo
from src.gestor import GestorPrestamos


def test_prestamo_exitoso_cambia_disponibilidad():
    osc = Equipo("EQ-01", "Osciloscopio Digital", 5.0)
    gestor = GestorPrestamos("Ing. Mendoza")
    gestor.registrar_prestamo(osc)
    assert osc.disponible is False
    assert len(gestor.prestamos_activos) == 1


def test_no_permite_prestar_equipo_ocupado():
    fuente = Equipo("EQ-02", "Fuente DC", 3.5)
    gestor = GestorPrestamos("Ing. Mendoza")
    gestor.registrar_prestamo(fuente)
    with pytest.raises(ValueError):
        gestor.registrar_prestamo(fuente)


def test_aislamiento_entre_gestores():
    multimetro = Equipo("EQ-03", "Multímetro Fluke", 2.0)
    g1 = GestorPrestamos("Turno Mañana")
    g2 = GestorPrestamos("Turno Tarde")
    g1.registrar_prestamo(multimetro)
    assert len(g2.prestamos_activos) == 0


def test_calculo_multa_con_y_sin_retraso():
    analizador = Equipo("EQ-04", "Analizador Lógico", 4.5)
    gestor = GestorPrestamos("Ing. Mendoza")
    assert gestor.calcular_multa(analizador, 0) == 0.0
    assert gestor.calcular_multa(analizador, -2) == 0.0
    assert gestor.calcular_multa(analizador, 3) == 13.50




