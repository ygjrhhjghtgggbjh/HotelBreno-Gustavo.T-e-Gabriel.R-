from hospede import Hospede
from gerente import Gerente
from recepcionista import Recepcionista
from tecnico_manutencao import TecnicoManutencao
from tecnico_recepcao import TecnicoRecepcao
from quartos import QuartoSimples, QuartoLuxo
from RGB import RGB
import os

hospedes = []
funcionarios = []
quartos = [
    QuartoSimples(101, 100),
    QuartoSimples(102, 120),
    QuartoLuxo(201, 300, ["Café da manhã", "Jacuzzi"]),
]

gerente = Gerente("Jorge", 40, "G001", 8000)
recep = Recepcionista("FIFI labubu", "R01", 28, 2000, "manhã")
tecnico = TecnicoManutencao("Carlinhos Maia", 35, "TM001", 2500, "Elétrica")
tec_recep = TecnicoRecepcao("Estevinho", "Tr01", 30, 2300, "tarde", "Ar-condicionado")

funcionarios.extend([gerente, recep, tecnico, tec_recep]) 
texto=(""" 
━━━━━━━━━━━━━━ ★ ━━━━━━━━━━━━━━
    █░▒█ █▀▀█ ▀▀█▀▀ █▀▀ █░░
    █▀▀█ █░░█ ░░█░░ █▀▀ █░░
    █░▒█ ▀▀▀▀ ░░▀░░ ▀▀▀ ▀▀▀
           ★ ★ ★ ★ ★            
    █▀▀█ █▀▀█ █▀▀ █▀▀▄ █▀▀█
    █▀▀▄ █▄▄▀ █▀▀ █░░█ █░░█
    █▄▄█ ▀░▀▀ ▀▀▀ ▀░░▀ ▀▀▀▀                
━━━━━━━━━━━━━━ ★ ━━━━━━━━━━━━━━
  1  Registrar hóspede
  2  Listar hóspedes
  3  Atribuir quarto
  4  Fazer checkout
  5  Mostrar quartos
  6  Relatório funcionários
  7  Sair
━━━━━━━━━━━━━━ ★ ━━━━━━━━━━━━━━            

░░░░░░░░░░░░░▄▐░░░░
░░░░░░░▄▄▄░░▄██▄░░░
░░░░░░▐▀█▀▌░░░░▀█▄░
░░░░░░▐█▄█▌░░░░░░▀█▄
░░░░░░░▀▄▀░░░▄▄▄▄▄▀▀
░░░░░▄▄▄██▀▀▀▀░░░░░
░░░░█▀▄▄▄█░▀▀░░░░░░
░░░░▌░▄▄▄▐▌▀▀▀░░░░░
░▄░▐░░░▄▄░█░▀▀░░░░░
░▀█▌░░░▄░▀█▀░▀░░░░░
░░░░░░░░▄▄▐▌▄▄░░░░░
░░░░░░░░▀███▀█▄░░░░
░░░░░░░▐▌▀▄▀▄▀▐░░░░
░░░░░░░▐▀░░░░░░▐▌░░
░░░░░░░█░░░░░░░░█░░
░░░░░░▐▌░░░░░░░░░█░
                      
━━━━━━━━━━━━━━ ★ ━━━━━━━━━━━━━━""")
RGB(texto, 0.1).start()
def menu():

    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        print(f"""{texto}    
""")
        
        
        op = input("""      Insira a sua opcao\n
━━━━━━━━━━━━━━ ★ ━━━━━━━━━━━━━━\n
🠖 """)

        if op == "1":
            nome = input("Nome: ")
            idade = int(input("idade:  "))
            dias = int(input("dias de estadia:  "))
            h = Hospede(nome, idade, dias)
            recep.registrar_hospede(h, hospedes)
            input()

        elif op == "2":
            recep.listar_hospedes(hospedes)
            input()

        elif op == "3":
            nome = input("Nome do hospede:  ")
            num = int(input("numero do quarto: "))
            h = next((x for x in hospedes if x.nome == nome), None)
            q = next((x for x in quartos if x.numero == num), None)
            if h and q:
                h.atribuir_quarto(q)
            input()

        elif op == "4":
            nome = input("nome do hospede:  ")
            h = next((x for x in hospedes if x.nome == nome), None)
            if h:
                h.checkout()
            input()

        elif op == "5":
            for q in quartos:
                q.mostrar_informacoes()
            input()

        elif op == "6":
            gerente.gerar_relatorio(funcionarios)
            input()

        elif op == "7":
            print("ADEUS..")
            break

        else:
            print("OpcAo invAlida (erro) ")

if __name__ == "__main__":
    menu()
