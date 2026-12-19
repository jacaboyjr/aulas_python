palavra_digitada = input("Digite uma palavra: ")

nome = "wanderley"

for letra in palavra_digitada:
    if letra in nome:
        print(f'{letra} FAZ parte do meu nome')
    elif letra not in nome:
        print(f'{letra} NÃO faz parte do meu nome')
        


"""
Vamos pedir uma palavra para o usuário e então usaremos uma string dentro do for para mostrar letra por letra.	
Dica:
Use um input() para pedir uma palavra para o usuário.
Com um for, vamos passar por cada letra da palavra.
Use if, elif e else para testar se essa letra é uma das letras do seu nome.
Use o print() para mostrar essa letra e então dizer se ela é uma das letras do seu nome ou não
"""