
candidato_nome = input("Digite o nome do candidato a vaga: ")
idade = int(input("Digite a idade do candidato: "))
possui_experiencia = input("Informe se o candidato possui experiência (SIM | NAO): ")
antecedentes_criminais = input("Informe se o candidato tem antecedentes criminais (SIM | NAO): ")
ensino_superior =  input("Informe se o candidato tem ensino superior (SIM | NAO): ")
indicacao =  input("Informe se o candidato tem indicacao interna da empresa (SIM | NAO): ")


if idade < 18:
    print(f"Candidato {candidato_nome} não possui idade suficiente para a vaga! ")
elif idade >= 18 and possui_experiencia.lower() == "sim" and antecedentes_criminais.lower() == "nao":
    print(f"Candidato {candidato_nome} possui todos os pré-requisitos necessários, pode ser contratado.")
elif idade >= 18 and possui_experiencia.lower() == 'nao' and antecedentes_criminais.lower() == 'nao' and (ensino_superior.lower() == 'sim' or indicacao.lower() == 'sim'):
    print(f"Candidato {candidato_nome} não tem todos os pré-requisitos porém possui ensino superior ou foi indicado internemente, pode ser chamado para entrevista.")
else:
    print(f"Candidato {candidato_nome}, não possui nenhum pré-requisito, com isso será rejeitado para a vaga.")



"""
Vamos desenvolver um sistema para avaliar candidatos para uma vaga de emprego. O candidato só será contratado se:
Tem mais de 18 anos
e Tem experiência na área 
e Não possui antecedentes criminais

Se o candidato não tem experiência, mas tem pelo menos ensino superior completo ou foi indicado por alguém da empresa
e não tem antecedentes então será chamado para uma entrevista. Em todos os outros casos, o candidato será rejeitado.
"""