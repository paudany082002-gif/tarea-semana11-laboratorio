import math
class TarifadorParqueadero:
    def __init__(self, tarifa_hora: float):
        if tarifa_hora <= 0:
            raise ValueError("La tarifa debe ser mayor a 0")
        self.tarifa_hora = tarifa_hora

    def calcular_monto(self, minutos: int, es_estudiante: bool = False) -> float:
        if minutos < 0:
            raise ValueError("Los minutos deben ser mayor o igual a 0")
        if minutos <= 15:
            return 0.0
        horas = math.ceil(minutos / 60)
        monto = self.tarifa_hora * horas
        if es_estudiante:
            monto = monto * 0.80
        return round(monto, 2)


#Nombre: Paula Vela y Gabriela Caiza