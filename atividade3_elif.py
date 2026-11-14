idade = int(input("Digite sua idade: "))
ingresso = input("Possui ingresso para entrada (SIM | NÃO) ? ")
autorizacao_pais = input("Possui autorização dos pais (SIM | NÃO) ? ")
lista_vip = input("É convidado VIP (SIM | NÃO) ? ")

if idade < 12:
    print(f"Entrada negada !! você possui idade inferior a permitida (anos: {idade}).")
elif idade < 18 and autorizacao_pais.lower() == "sim" and (ingresso.lower() == "sim" or lista_vip.lower() == "sim"):
    print(f"Entrada permitida menor de idade (anos: {idade}) porêm possui autorização dos pais e ingresso ou VIP.")
elif idade >= 18 and (ingresso.lower() == "sim" or lista_vip.lower() == "sim"):
    print(f"Entrada permitida você tem {idade} e possui ingresso ou VIP.")
else:
    print(f"Você não possui pré requisitos de entrada. ENTRADA NEGADA !!!")

"""
A entrada é permitida se a pessoa tem idade maior ou igual a 18 anos e tem ingresso.
Se a pessoa tem menos de 18 anos, só pode entrar com autorização dos pais e ingresso.
Pessoas com idade menor que 12 anos não podem entrar de jeito nenhum
Se a pessoa disser que está na lista VIP, pode entrar mesmo sem ingresso.
Caso contrário, a entrada deve ser negada.
"""

