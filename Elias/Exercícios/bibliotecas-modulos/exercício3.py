#Um professor deseja fazer um sorteio entre quatro alunos para escolher quem vai apagar o quadro. Escreva um programa que peça o nome dos quatro alunos e selecione aleatoriamente um deles para essa tarefa.
import random
aluno1 = input ("Digite seu nome: ")
aluno2 = input ("Digite seu nome: ")
aluno3 = input ("Digite seu nome: ")
aluno4 = input ("Digite seu nome: ")
nomes = aluno1, aluno2, aluno3, aluno4
print (random.choice(nomes))