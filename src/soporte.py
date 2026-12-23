class ColaSoporte:
    def __init__(self) -> None:
        self.cola: list[str] = []

    def agregar_ticket(self, codigo: str, prioridad: str) -> None:
        if prioridad not in ("alta", "normal"):
            raise ValueError("Prioridad incorrecta")
        if not codigo or not codigo.strip():
            raise ValueError("El codigo no puede estar vacio ni contener espacios en blanco")

        if prioridad == "alta":
            self.cola.insert(0, codigo)
        elif prioridad == "normal":
            self.cola.append(codigo)

    def atender_siguiente(self) -> str:
        if not self.cola:
            raise IndexError("La cola esta vacia")
        return self.cola.pop(0)

    def pendientes(self) -> int:
        return len(self.cola)

# Nombres: Paula Vela y Gabirela Caiza
