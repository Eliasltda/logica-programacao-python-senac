#Desenvolva um script que leia 2 números, em seguida mostre qual o menor, qual o maior e se há igualdade entre eles.

num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))

if num1==num2:
    print("Os números são iguais")
elif num1>num2:
    print(f"{num1} é maior que {num2}, portanto não são iguais")
elif num2>num1:
    print(f" {num2} é maior que {num1}, portanto não são iguais")
else:
    print("Você não digitou um número")