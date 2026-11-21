numero_usuario = 5
numero_certo = 8


while numero_usuario != numero_certo:
    
    numero_usuario = int(input("Digite o numero entre 1 e 10 que verificarei se acertou: "))

    if numero_usuario < numero_certo:
        print(f"Tente um numero maior que {numero_usuario}")
    elif numero_usuario > numero_certo:
        print(f"Tente um numero menor que {numero_usuario}")
    else:
        print(f"Parabens você acertou !! numero escolhido é o {numero_certo}")





"""
Vamos criar um jogo que pede ao usuário para adivinhar um número secreto entre 1 e 10.

O usuário deve digitar o número que ele está tentando adivinhar e o programa deve dizer se o número
secreto é maior, menor ou se ele acertou.

O jogo deve continuar até o usuário acertar.
"""