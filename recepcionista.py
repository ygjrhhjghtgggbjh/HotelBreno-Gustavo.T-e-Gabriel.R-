from funcionario import Funcionario

class Recepcionista(Funcionario):
    TURNOS_VALIDOS = {"manhã", "tarde", "noite"}

    def __init__(self, nome, idade, matricula, salario, turno="manhã"):
        super().__init__(nome, idade, matricula, salario)
        if turno not in self.TURNOS_VALIDOS:
            raise ValueError("Turno inválido. Valores válidos: manhã, tarde, noite.")
        self._turno = turno

    @property
    def turno(self):
        return self._turno

    @turno.setter
    def turno(self, valor):
        if valor not in self.TURNOS_VALIDOS:
            raise ValueError("Turno invalido. Valores válidos: manhã, tarde, noite.")
        self._turno = valor

    def mostrar_informacoes(self):
        super().mostrar_informacoes()
        print(f"Turno: {self._turno}")

    def registrar_hospede(self, hospede, lista_hospedes):
        lista_hospedes.append(hospede)
        print(f"Hóspede {hospede.nome} registado por {self.nome}.")

    def listar_hospedes(self, lista_hospedes):
        print(f"hospedes registados por {self.nome}:")
        for h in lista_hospedes:
            h.mostrar_informacoes()
