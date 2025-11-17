from pessoa import Pessoa

class Funcionario(Pessoa):
    def __init__(self, nome, idade, matricula, salario):
        super().__init__(nome, idade)
        self._matricula = matricula
        self._salario = salario

    @property
    def nome(self):
        return self._nome

    @nome.setter
    def nome(self, valor):
        if not valor:
            raise ValueError("O nome nao pode ser vazio.")
        self._nome = valor

    @property
    def idade(self):
        return self._idade

    @idade.setter
    def idade(self, valor):
        if valor < 16:
            raise ValueError("O funcionario deve ter pelo menos 16 anos.")
        self._idade = valor

    @property
    def matricula(self):
        return self._matricula

    @matricula.setter
    def matricula(self, valor):
        if not valor:
            raise ValueError("A matricula nao pode ser vazia.")
        self._matricula = valor

    @property
    def salario(self):
        return self._salario

    @salario.setter
    def salario(self, valor):
        if valor < 0:
            raise ValueError("O salario nao pode ser negativo.")
        self._salario = valor

    def mostrar_informacoes(self):
        print(f"Nome: {self._nome}")
        print(f"idade: {self._idade}")
        print(f"Matricula: {self._matricula}")
        print(f"Salario: {self._salario:.2f}$")