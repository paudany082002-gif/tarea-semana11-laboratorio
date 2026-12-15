class Equipo:
    def __init__(self, codigo: str, nombre: str, tarifa_multa_diaria: float) -> None:
        if tarifa_multa_diaria < 0:
            raise ValueError("La tarifa de multa no puede ser negativa.")
        self.codigo = codigo
        self.nombre = nombre
        self.tarifa_multa_diaria = float(tarifa_multa_diaria)
        self.disponible: bool = True

