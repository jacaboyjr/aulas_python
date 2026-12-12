pontos_capricho = 10
pontos_ingredientes = 10

# Humor
pontos_prato = 8

while pontos_prato >= 8 and pontos_prato <= 12 and pontos_prato != 10:
    
    quantidade_pontos_capricho = int(input("Digite quantidade de pontos gastos com capricho: "))
    quantidade_pontos_ingrediente = int(input("Digite quantidade de pontos gastos com ingrediente: "))

    if quantidade_pontos_capricho > pontos_capricho:
        quantidade_pontos_capricho = pontos_capricho
        
    if quantidade_pontos_ingrediente > pontos_ingredientes:
        quantidade_pontos_ingrediente = pontos_ingredientes






"""
    Vamos cozinhar! Você é um chef de cozinha tentando impressionar um crítico gastronômico para 
    conseguir a sua estrela Michelin. 
 
Começamos com 10 pontos de capricho e 10 pontos de ingredientes.
Você irá continuar trazendo pratos até o crítico ficar impressionado ou horrorizado.

Para cada prato, o usuário deve escolher uma quantidade de pontos para gastar de capricho e ingredientes.
------
Se o usuário escolher uma quantidade maior de pontos do que tem, ele irá usar tudo que tem ao invés 
do número escolhido. 

Se o usuário tentar usar uma quantidade negativa, usa 0. 

Em casos normais, subtraia a quantidade de pontos que ele escolheu usar do total de pontos que ele tem disponível.

O nível do prato é 1.5*capricho + ingredientes-3 

Continua=>

"""