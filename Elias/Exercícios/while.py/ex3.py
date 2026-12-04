#Criar um programa para calcular a média de um conjunto de 10 valores inteiros fornecidos em uma
#unidade de entrada qualquer
soma=0
contador= 0

while contador <=10:
        valor = int(input("Digite um número: "))
        soma+=valor
        contador+=1
media=soma /10
print(f"A media dos valores é {media}")