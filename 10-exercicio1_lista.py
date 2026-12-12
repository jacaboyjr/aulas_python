lista_alunos = ["João", "Luiza", "Wanderley", "Larissa", "Kaua", "Isadora"]

print(f"Digite um número para encontrar um aluno na lista [1 ao 6]: {lista_alunos}")

numero_aluno = int(input("Digite o número do Aluno a ser encontrado: "))
# Diminuindo o numero digitado pelo usuário para que fique dentro do Range da Lista (0 ao 5)
numero_aluno -= 1

if numero_aluno >= len(lista_alunos):
    print(f"Numero digitado é superior ao tamanho da lista, lista possui {len(lista_alunos)} elementos. ")
elif numero_aluno < 0:
    print(f"Numero digitado é inferior ao tamanho da lista, lista possui {len(lista_alunos)} elementos. ")
else:
    print(f"Você escolheu o aluno de indíce {numero_aluno} que se refere a {lista_alunos[numero_aluno]}")




"""
Vamos fazer uma lista dos alunos da nossa turma, então vamos encontrar você na lista usando esse número como um índice da lista. Dica: 
Use uma lista para guardar as strings dos nomes de cada aluno, em ordem alfabética.
Use um print() para explicar o programa e para mostrar a lista de alunos
Use input() para receber um número do usuário
Use if, elif, else para dar print() de uma mensagem de erro se o usuário colocou um número menor ou maior que os índices da lista, ou um print() do nome referente ao índice que ele escreveu.
"""