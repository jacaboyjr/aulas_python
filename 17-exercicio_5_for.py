paladino = 10
monstro = 10

total_acoes = 4

poder_atacar_espada = 0
poder_curar = 1
poder_raio = 1

quantidade_vida_espada = 3
quantidade_vida_curar = 6
quantidade_vida_raio = 6
quantidade_vida_monstro = 5

for rodada in range(1, total_acoes + 1):
    print(f"Rodada atual : {rodada}, você ainda tem {total_acoes - rodada} rodadas sobrando.")
    print(f"Quantidade de vida Paladino : {paladino}")
    print(f"Quantidade de vida Monstro : {monstro}")
    jogador = input(f"Escolha a sua ação: (Espada | Curar | Raio): ").lower()

    if jogador == "espada":
        monstro -= quantidade_vida_espada
        print(f"Golpe de espada bem sucedido danos : {quantidade_vida_espada}")
    elif jogador == "curar":
        if poder_curar > 0:
            paladino += quantidade_vida_curar
            poder_curar -= 1 
            print(f"Cura pontos de vida : {quantidade_vida_curar}")
        else:
             print("Você já usou o poder de cura disponível !!")
    elif jogador == "raio":
        if poder_raio > 0:
            monstro -= quantidade_vida_raio
            poder_raio -= 1
        else:
            print("Você já usou o poder de raio disponível !!")
        
    else:
        print("Como o valor foi digitado incorretamente você perdeu a sua vez !!")

    if monstro > 0:
        paladino -= quantidade_vida_monstro
        print(f"O Monstro atacou !! causou -{quantidade_vida_monstro} pontos de vida")   
    
    
    if paladino <= 0:
        print(f"Você Morreu Jogo encerrado, quantidade de vidas {paladino}")
        break
    elif monstro <= 0:
        print(f"Mostro Morreu Jogo encerrado, quantidade de vidas {monstro}")
        break

    


"""
Vamos fazer um RPG de turno! Você é um Paladino tentando salvar a cidade de um monstro.
Você tem 4 segundos/ações para derrotar o monstro antes da cidade ser destruída.
Suas ações são: atacar com a espada (pode fazer quantas vezes quiser), curar (só pode 1 vez), raio (só pode 1 vez).
Os dois começam com 10 de vida. 
Espada tira 3 de vida, curar da 6 de vida a você e raio tira 6 de vida. O monstro sempre te ataca tirando 5 de vida de você.
Dica: Use variáveis para as vidas e a quantidade de poderes.
Use range() dentro do for para a quantidade de rodadas.
Mostre quanta vida cada jogador tem e quantas rodadas/segundos ele tem.ok
Use input para o jogador escolher sua ação.
Use if, elif e else para executar a ação escolhida pelo jogador.
Se o monstro estiver vivo, ele te ataca.
Use break se alguém morrer durante o combate. No final, diga quem ganhou a luta.
"""