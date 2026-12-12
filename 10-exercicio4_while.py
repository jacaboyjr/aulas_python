
capricho = 10
ingredientes = 10
humor = "Neutro"

while humor == "Neutro":

    print(f"\nQuantidade de Capricho: {capricho}")
    print(f"Quantidade de Ingredientes: {ingredientes}\n")

    quantidade_capricho = int(input("Digite a quantidade de pontos de capricho a ser utilizado:  "))
    quantidade_ingrediente = int(input("Digite a quantidade de pontos de ingredientes a ser utilizada:  "))
   
    if quantidade_capricho > capricho:
        quantidade_capricho = capricho
        print(f"Você tentou utilizar uma quantidade maior do que a disponível para capricho, você recebeu apenas {capricho}")
    elif quantidade_capricho < 0:
        quantidade_capricho = 0
        print(f"Você tentou utilizar uma quantidade negativa de capricho, você recebeu 0.")


    if quantidade_ingrediente > ingredientes:
        quantidade_ingrediente = ingredientes
        print(f"Você tentou utilizar uma quantidade maior do que a disponível para ingredientes, você recebeu apenas {ingredientes}")
    elif quantidade_ingrediente < 0:
        quantidade_ingrediente = 0
        print(f"Você tentou utilizar uma quantidade negativa de ingredientes, você recebeu 0.")

    capricho -= quantidade_capricho
    ingredientes -= quantidade_ingrediente

    nivel_prato = (1.5 * quantidade_capricho) + quantidade_ingrediente - 3

    if nivel_prato == 10:
        humor = "Impressionado"
        print(f"Excelente, o crítico ficou {humor} nível do prato nota {nivel_prato}, você ganhou uma estrela Michelin !!!")
    elif 8 <= nivel_prato <= 12:
        print(f"Seu prato não alterou o humor do crítico, ele continua {humor}, nível do prato nota {nivel_prato}, tente novamente com outro prato !!!")
    else:
        humor = "Horrorizado"
        print(f"Crítico ficou {humor}, devido ao nível do prato ser {nivel_prato} ele foi embora.")
        

        


       
"""
Vamos cozinhar! Você é um chef de cozinha tentando impressionar um crítico gastronômico para conseguir a sua estrela Michelin.  
Começamos com 10 pontos de capricho e 10 pontos de ingredientes.
Você irá continuar trazendo pratos até o crítico ficar impressionado ou horrorizado.
Para cada prato, o usuário deve escolher uma quantidade de pontos para gastar de capricho e ingredientes.
-----------------------------

Se o usuário escolher uma quantidade maior de pontos do que tem, ele irá usar tudo que tem ao invés do número escolhido. 

Se o usuário tentar usar uma quantidade negativa, usa 0. 

Em casos normais, subtraia a quantidade de pontos que ele escolheu usar do total de pontos que ele tem disponível.

O nível do prato é 1.5 * capricho + ingredientes-3 

Continua=>

Se o nível for exatamente 10, o crítico fica  impressionado e te dá a estrela Michelin.

Se o nível for entre 8 e 12, o crítico continua neutro e você pode fazer outro prato para tentar de novo.

Caso contrário, ele fica horrorizado e vai embora.

"""
