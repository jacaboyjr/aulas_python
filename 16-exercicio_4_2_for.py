perguntas = ["Qual é a capital do Brasil?", "Quantos dias tem uma semana?", "De que cor é o céu em um dia limpo?"]
respostas = ["brasilia", "7", "azul"]
respostas_alternativas = ["brasília", "sete", "azul"]
acertos = 0


for indice in range(len(perguntas)):

    print(perguntas[indice])
    resposta_jogador = input("Digite sua resposta para a pergunta acima: ").lower().strip()
    if resposta_jogador == respostas[indice] or (resposta_jogador == respostas_alternativas[indice]):
        print(f"Parabens você acertou!!!")
        acertos += 1
    elif resposta_jogador == "":
        print(f"Você não escreveu uma resposta válida.")
    else:
        print(f"Infelizmente você errou :( , resposta certa: {respostas[indice]} ")

print(f"Quantidade de acertos = {acertos}")






"""
Vamos fazer um Quiz! Mostraremos 3 perguntas na tela (guardadas em uma lista) ok
e o jogador deve escrever sua resposta para cada pergunta. Diremos quantas ele acertou.ok

Dica: Use uma lista de perguntas e uma lista de respostas certas.
Use o for para passar por cada pergunta.
Use input() para receber a resposta do usuário.
Use if, elif e else para dizer se o jogador acertou, errou ou se ele não escreveu nada.
Use if, elif e else para dizer quantas respostas o jogador acertou.
"""