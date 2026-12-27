# CRIAÇÃO DE UMA URNA ELETRÔNICA UTILIZANDO PYTHON

# TENTATIVA DE IMPLEMENTAÇÃO DE PROGRAMAÇÃO ORIENTADA A OBJETOS COM O OBJETIVO DE MELHORIA

import os

estado = "menu"

def nomeloja():
    print("""
♡₊˚・₊✧・₊˚・₊✧ 🦢 ✧₊・₊˚・₊✧・₊˚♡

             V O T E
             A Q U I

♡₊˚・₊✧・₊˚・₊✧ 🦢 ✧₊・₊˚・₊✧・₊˚♡
""")

# CRIANDO A CLASSE
class Categoria:
    def __init__(self, titulo, candidato1, numero_votacao1, candidato2, numero_votacao2, candidato3, numero_votacao3, pergunta):
        self.titulo = titulo
        self.candidato1 = candidato1
        self.candidato2 = candidato2
        self.candidato3 = candidato3
        self.nulo = 0
        self.branco = 0
        self.votos1 = 0
        self.votos2 = 0
        self.votos3 = 0
        self.numero_votacao1 = numero_votacao1
        self.numero_votacao2 = numero_votacao2
        self.numero_votacao3 = numero_votacao3
        self.pergunta = pergunta

    def apresentar_candidatos(self):
        print(self.titulo)
        print(self.pergunta)
        print(self.numero_votacao1, "-", self.candidato1)
        print(self.numero_votacao2, "-", self.candidato2)
        print(self.numero_votacao3, "-", self.candidato3)
        print("0 - Voto em Branco ⚪")
        print("Qualquer outro Número - Voto Nulo")

    def votar(self):
        self.apresentar_candidatos()
        while True:
            texto = input("Insira o número do candidato que você escolheu: ")  # lê como texto, sem converter
            if not texto.isdigit():  # se estiver vazio ou tiver algo que não é dígito
                print("Entrada inválida. Digite apenas números.")  # avisa a pessoa
                continue  # volta para o começo do while e pede de novo
            escolha = int(texto)  # só chega aqui se forem dígitos, então pode converter
            if escolha == self.numero_votacao1:
                print(f"Você apertou para votar em {self.numero_votacao1} - {self.candidato1}")
                confirmacao = input("Confirme o seu voto: S - Sim     /     N - para Não: ")
                if confirmacao == 'S' or confirmacao == 's':
                    print(f"Você votou em {self.numero_votacao1} - {self.candidato1}")
                    self.votos1 = self.votos1 + 1
                    break
            elif escolha == self.numero_votacao2:
                print(f"Você apertou para votar em {self.numero_votacao2} - {self.candidato2}")
                confirmacao = input("Confirme o seu voto: S - Sim     /     N - para Não: ")
                if confirmacao == 'S' or confirmacao == 's':
                    print(f"Você votou em {self.numero_votacao2} - {self.candidato2}")
                    self.votos2 = self.votos2 + 1
                    break
            elif escolha == self.numero_votacao3:
                print(f"Você apertou para votar em {self.numero_votacao3} - {self.candidato3}")
                confirmacao = input("Confirme o seu voto: S - Sim     /     N - para Não: ")
                if confirmacao == 'S' or confirmacao == 's':
                    print(f"Você votou em {self.numero_votacao3} - {self.candidato3}")
                    self.votos3 = self.votos3 + 1
                    break
            elif escolha == 0:
                print("Você apertou para votar em Branco ⚪")
                confirmacao = input("Confirme o seu voto: S - Sim     /     N - para Não: ")
                if confirmacao == 'S' or confirmacao == 's':
                    print("Você votou em Branco")
                    self.branco = self.branco + 1
                    break
            else:
                print("Você apertou para votar NULO")
                confirmacao = input("Confirme o seu voto: S - Sim     /     N - para Não: ")
                if confirmacao == 'S' or confirmacao == 's':
                    print("Você votou Nulo")
                    self.nulo = self.nulo + 1
                    break

    def mostrar_resultados(self):
        lista = [
            {"candidato": self.candidato1, "votos": self.votos1},
            {"candidato": self.candidato2, "votos": self.votos2},
            {"candidato": self.candidato3, "votos": self.votos3},
            {"candidato": "Voto em Branco ⚪", "votos": self.branco},
            {"candidato": "Voto Nulo", "votos": self.nulo}
        ]

        print(f"Quantidade de votos para a categoria {self.titulo}")

        total_votos = sum(item["votos"] for item in lista)
        for item in lista:
            porcentagem = (item["votos"] / total_votos) * 100 if total_votos > 0 else 0
            print(f"{item['candidato']} = {item['votos']} ({porcentagem:.1f}%)")

# CRIANDO OS OBJETOS

meninas_malvadas = Categoria(
    "💗 Meninas Malvadas",
    "Regina George 👑",
    11111,
    "Cady Heron 💕",
    22222,
    "Gretchen Wieners 💄",
    33333,
    "Quem você escolheria? 💅"
)

mentalista = Categoria(
    "🧠 O MENTALISTA",
    "Patrick Jane 🖤",
    1111,
    "Teresa Lisbon 👮‍♀️",
    2222,
    "Kimball Cho 💼",
    3333,
    "Qual personagem você prefere? 🔎"
)

stranger_things = Categoria(
    "👾 STRANGER THINGS",
    "Eleven 🧇",
    11,
    "Eddie Munson 🎸",
    22,
    "Steve Harrington 🧢 ",
    33,
    "Quem é o seu favorito? 👀"
)

homem_aranha = Categoria(
    "🕷️ HOMEM-ARANHA",
    "Tobey Maguire 🕷️",
    11,
    "Andrew Garfield 🕸️",
    22,
    "Tom Holland 🕷️",
    33,
    "Qual personagem você prefere? 🔎"
)

rapunzel = Categoria(
    "💜 RAPUNZEL",
    "Rapunzel💜",
    111,
    "Pascal🦎",
    222,
    "Flynn Rider🗡️",
    333,
    "Qual personagem de Enrolados você prefere? 💜"
)

maximus = Categoria(
    "Rapunzel - Melhor Amigo 💜",
    "Maximus💜",
    111,
    "Pascal🦎",
    222,
    "Flynn Rider🗡️",
    333,
    "Quem você escolheria para ser seu melhor amigo? 💜"
)

categorias = [
    meninas_malvadas,
    mentalista,
    stranger_things,
    homem_aranha,
    rapunzel,
    maximus
]

while True:
    match estado:
        case "menu":
            os.system("cls")
            nomeloja()
            print("")
            print("♡₊˚ Bem-vindo à sua urna de favoritos! 🎬 Vote no seu personagem preferido <3")
            print("")
            print("1. Realizar Votação 🎀")
            print("")
            estado = input("Digite qual menu você quer acessar: ")

        case "1":
            os.system("cls")
            for categoria in categorias:
                categoria.votar()
                print("\nVoto registrado com sucesso! ✅\n")
            input("Aperte ENTER para voltar ao menu...")
            estado = "menu"

        # Esse case não aparece no menu para que os usuários não possam saber o número de votos
        # O administrador deve observar o que precisa ser apertado para que se possa ver a lista de votação
        case  "Votos" | "Voto" | "voto" | "votos" | "V" | "v" :
            os.system("cls")
            for categoria in categorias:
                categoria.mostrar_resultados()
                print("\n")
            input("\nAperte ENTER para voltar ao menu...")
            estado = "menu"

        case "0":
            os.system("cls")
            print("Você saiu do programa!")
            break

        case _:
            print("Opção Inválida.")
            input("Aperte ENTER para tentar novamente...")
            estado = "menu"