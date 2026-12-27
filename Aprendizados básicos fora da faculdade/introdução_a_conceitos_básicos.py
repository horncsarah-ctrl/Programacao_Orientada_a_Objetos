# APRENDENDO A BASE DE PROGRAMAÇÃO ORIENTADA A OBJETOS

# CLASS: a forma/modelo
# OBJETO: as "coisas" criadas que seguem o padrão da class
# __INIT__: método que roda sozinho quando um objeto é criado, preparando seus atributos
# SELF: em quem acontece: neste objeto
# ATRIBUTOS: São as informações que cada objeto guarda, como dono e saldo.
# MÉTODO: São as ações do objeto, ou seja, funções que ficam dentro da classe.
# PARÂMETRO: o espaço em branco, é o que muda de um objeto para outro.
# VARIÁVEL SEM SELF: só existe dentro do método, some quando ele termina.
# WHILE TRUE: repete até encontrar um break.
# BREAK: sai da repetição.
# CONTINUE: volta para o começo da repetição.
# ISDIGIT: responde se o texto tem só dígitos.
# INT: transforma o texto em número.
# F-STRING: permite usar variáveis entre chaves dentro do texto.
# LISTA: guarda várias coisas em ordem, inclusive objetos.
# DICIONÁRIO: guarda informações em pares de chave e valor.
# FOR: passa por cada item da lista, um de cada vez.
# SUM: soma vários valores.
# MATCH/CASE: escolhe o que fazer de acordo com o valor, como um menu.

# COMO PENSAR PARA CRIAR UMA CLASSE:
# 1. O que se repete? Isso vira a class.
# 2. O que muda de um para outro? Isso vira parâmetro.
# 3. O que cada objeto guarda? Isso vira atributo.
# 4. O que cada objeto faz? Isso vira método.

# EXEMPLO: COFRINHO, todos funcionam igual, mas cada um tem seu dono e seu dinheiro

# Criando a primeira classe
class Cofrinho:  # o molde
    def __init__(self, dono):  # preparação inicial, dono é o parâmetro
        self.dono = dono  # informação: dono
        self.saldo = 0  # informação: saldo

    def apresentar(self):  # ação de mostrar quem é o dono
        print(f"Cofrinho de {self.dono}")  # f-string com o atributo

    def guardar(self, valor):  # ação de guardar dinheiro
        self.saldo = self.saldo + valor  # soma só no saldo deste cofrinho

    def depositar(self):  # ação que pergunta o valor para a pessoa
        self.apresentar()  # um método chamando outro do mesmo objeto
        while True:  # repete até confirmar
            texto = input("Quanto deseja guardar? ")  # variável sem self, lê como texto
            if not texto.isdigit():  # se não for só dígitos
                print("Entrada inválida. Digite apenas números.")  # avisa
                continue  # pergunta de novo
            valor = int(texto)  # agora pode virar número
            confirmacao = input("Confirma? S - Sim / N - Não: ")  # pede confirmação
            if confirmacao == 'S' or confirmacao == 's':  # aceita maiúscula ou minúscula
                self.guardar(valor)  # soma no saldo
                break  # sai do while

    def mostrar_saldo(self, total):  # total é o dinheiro de todos os cofrinhos
        porcentagem = (self.saldo / total) * 100 if total > 0 else 0  # evita dividir por zero
        print(f"{self.dono} = {self.saldo} ({porcentagem:.1f}%)")  # .1f mostra uma casa decimal


cofre_ana = Cofrinho("Ana")  # cria o cofre da Ana
cofre_bia = Cofrinho("Bia")  # cria o cofre da Bia
cofre_ana.guardar(10)  # guarda 10 no cofre da Ana
print(cofre_ana.saldo)  # mostra 10
print(cofre_bia.saldo)  # mostra 0, pois nada mudou no cofre da Bia

# Mostrando atributos
print(cofre_ana.dono)  # o ponto significa "de": o dono do cofre da Ana

cofres = [cofre_ana, cofre_bia]  # lista de objetos
estado = "menu"  # guarda em qual parte do programa estamos

while True:  # mantém o programa aberto
    match estado:  # olha o valor de estado
        case "menu":  # tela inicial
            print("\n1 - Depositar  |  2 - Ver saldos  |  0 - Sair")  # opções
            estado = input("Escolha: ")  # muda o estado

        case "1":  # depositar em todos
            for cofre in cofres:  # pega um objeto por vez
                cofre.depositar()  # cada um faz o seu depósito
            estado = "menu"  # volta ao menu

        case "2":  # mostrar resultados
            lista = [  # lista de dicionários
                {"dono": cofre_ana.dono, "saldo": cofre_ana.saldo},  # chave: valor
                {"dono": cofre_bia.dono, "saldo": cofre_bia.saldo}
            ]
            total = sum(item["saldo"] for item in lista)  # soma todos os saldos
            for cofre in cofres:  # passa por cada cofrinho
                cofre.mostrar_saldo(total)  # mostra saldo e porcentagem
            estado = "menu"  # volta ao menu

        case "0":  # sair
            print("Você saiu do programa!")  # despedida
            break  # encerra o while

        case _:  # qualquer outra coisa
            print("Opção Inválida.")  # avisa
            estado = "menu"  # volta ao menu