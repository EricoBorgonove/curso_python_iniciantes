

def saudar_aniversario (nome, nascimento):
    ano_atual = 2026
    idade = ano_atual - nascimento
    print (f"Feliz aniversário {nome}, você tem {idade} anos de vida")

aniversariante = input ("Digite o nome do aniversariante: ")
ano_nascimento = int (input (f"{aniversariante} digite o ano que você nasceu: "))
saudar_aniversario (aniversariante, ano_nascimento)


