from abc import ABC, abstractmethod

class Quarto(ABC):
    def __init__(self, numero, tipo, preco_diaria):
        self.numero = numero
        self.tipo = tipo
        self._preco_diaria = preco_diaria
        self._ocupado = False

    @property
    @abstractmethod
    def ocupado(self):
        pass

    @abstractmethod
    def ocupar(self):
        pass

    @abstractmethod
    def liberar(self):
        pass

    @property
    @abstractmethod
    def preco_diaria(self):
        pass

    @preco_diaria.setter
    @abstractmethod
    def preco_diaria(self, valor):
        pass


class QuartoSimples(Quarto):
    def __init__(self, numero, preco_diaria):
        super().__init__(numero, "Simples", preco_diaria)

    @property
    def ocupado(self):
        return self._ocupado

    def ocupar(self):
        self._ocupado = True

    def liberar(self):
        self._ocupado = False

    @property
    def preco_diaria(self):
        return self._preco_diaria

    @preco_diaria.setter
    def preco_diaria(self, valor):
        if valor < 0:
            raise ValueError("Preço inválido")
        self._preco_diaria = valor

    def mostrar_informacoes(self):
        status = "Ocupado" if self._ocupado else "Livre"
        print(f"Quarto {self.numero} ({self.tipo}) - {self.preco_diaria}€ - {status}")


class QuartoLuxo(QuartoSimples):
    def __init__(self, numero, preco_diaria, extras=None):
        super().__init__(numero, preco_diaria)
        self.tipo = "Luxo"
        self.extras = extras or []

    def mostrar_informacoes(self):
        super().mostrar_informacoes()
        if self.extras:
            print("  Serviços extras:", ", ".join(self.extras))
