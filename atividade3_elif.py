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


