from funcionario import Funcionario

class Gerente(Funcionario):
    def __init__(self, nome, idade, matricula, salario):
        super().__init__(nome, idade, matricula, salario)

    
    def mostrar_informacoes(self):
        bonus = self.salario * 0.1
        super().mostrar_informacoes()
        print(f"Bonus: €{bonus:.2f}")


    def gerar_relatorio(self, funcionarios):
        print("\n━━━━━━ Relatório de Funcionários ━━━━━━")
        for f in funcionarios:
            f.mostrar_informacoes()
