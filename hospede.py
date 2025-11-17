from pessoa import Pessoa

class Hospede(Pessoa):
    def __init__(self, nome, idade, dias_estadia, quarto=None):
        super().__init__(nome, idade)
        self.dias_estadia = dias_estadia
        self._quarto = quarto

    @property
    def nome(self):
        return self._nome

    @nome.setter
    def nome(self, valor):
        self._nome = valor

    @property
    def idade(self):
        return self._idade

    @idade.setter
    def idade(self, valor):      
        self._idade = valor

    @property
    def quarto(self):
        return self._quarto

    @quarto.setter
    def quarto(self, quarto):
        if quarto.ocupado:
            print("Quarto já ocupado.")
        else:
            self._quarto = quarto
            quarto.ocupar()

    def atribuir_quarto(self, quarto):
        self.quarto = quarto

    def calcular_conta(self):
        if not self._quarto:
            return 0
        return self.dias_estadia * self._quarto.preco_diaria

    def checkout(self):
        if self._quarto:
            total = self.calcular_conta()
            print(f"{self.nome} fez checkout. Total: {total:.2f}€")
            self._quarto.liberar()
            self._quarto = None
        else:
            print("Hospede na tem quarto.")

    def mostrar_informacoes(self):
        num = self._quarto.numero if self._quarto else "Nenhum"
        print(f"Hospede: {self.nome}, Idade: {self.idade}, Quarto: {num}")
