filmes = ["O senhor dos Anéis", "Um Sonho de Liberdade", "O poderoso Chefão", "Galinha Pintadinha"]



for filme in filmes:
    if filme == "O senhor dos Anéis":
        print(f"{filme} é meu filme favorito.")
    elif filme == "Galinha Pintadinha":
        print(f"{filme} é o filme que menos gosto.")
    else:
        print(f"{filme} é um bom Filme")



"""
Vamos falar sobre filmes! Crie uma lista com pelo menos 4 filmes, 
dentre eles o seu filme favorito, pelo menos 1 filme que você detesta e pelo menos 2 outros filmes. 
Seu programa precisa mostrar na tela  o que você acha desses filmes.
Dica:
Faça uma lista para guardar os filmes como strings.
	Com um for, vamos passar por cada elemento dessa lista.
	Use 1 if, 1 elif e 1 else para testar se o filme é o seu favorito, é o que você não gosta ou é outro filme.
	Use print() para mostrar o nome do filme e o que você acha dele
"""