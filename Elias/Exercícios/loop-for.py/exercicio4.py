#Faça um programa em Python que leia um valor inteiro e mostre a tabuada de 1 a 10 do valor lido. Exemplo: "1x2=2"
num1 = int(input("Digite um número para ver a tabuada: "))

for i in range(1, 11):
    resultado = num1 * i
    print(f"{num1} x {i} = {resultado}")