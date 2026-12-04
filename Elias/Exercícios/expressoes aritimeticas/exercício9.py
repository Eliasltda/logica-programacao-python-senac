#9. Faça um programa que leia a idade de uma pessoa e diga em quantos meses, semanas e dias ela viveu até agora (aproximadamente). Considere 1 mês = 30 dias, 1 ano = 365 dias
idade = int (input("Digite a sua idade: "))
meses = idade*12
semanas = idade*52
dias = idade+365
print (f"você viveu (aproximadamente) {meses} meses, {semanas} semanas e {dias} dias")