import random

palpite = 0
limite = int(input("Digite o número Limite para advinhação: "))
numero_certo = random.randint(1, limite)
quantidade_chances = int(input("Digite o número de chances que terá no jogo: "))



while palpite != numero_certo and quantidade_chances > 0:
    palpite = int(input(f"Digite o numero entre 1 e {limite} que verificarei se acertou: "))

    if palpite < numero_certo:
        print(f"Tente um numero maior que {palpite}")
    elif palpite > numero_certo:
        print(f"Tente um numero menor que {palpite}")
    else:
        print(f"Parabens você acertou !! numero escolhido é o {numero_certo}")

    quantidade_chances -= 1
    print(f"Você tem {quantidade_chances} chances !!")

if quantidade_chances == 0 and palpite != numero_certo:
    print(f"Você perdeu, esgotaram as suas chances !")


"""
Vamos Melhorar aquele jogo! 
No mesmo programa, vamos deixar o usuário escolher de 1 até qual número podemos adivinhar.
Além disso, o usuário dirá a quantidade de chances para acertar o número.
Também vamos gerar um número aleatório para o jogador tentar acertar. 
Se acabarem as chances dele, use um print para dizer isso.

Utilize também import random, random.randint() e or ou and
"""