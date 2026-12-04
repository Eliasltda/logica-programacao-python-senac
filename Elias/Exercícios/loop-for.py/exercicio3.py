#Faça um programa que receba um número digitado pelo usuário e calcule a soma de todos os números de 1 até ao número digitado. Por exemplo, se o usuário digitou o número 4, a saída deve ser "1+2+3+4=10"
num1 = int(input("Digite um número: "))
adicao = 0
soma= ""

for i in range(1, num1 + 1):
    adicao= adicao+i
    soma= soma+str(i)
    if i != num1:
        soma += " + "

print(f"{soma} = {adicao}")