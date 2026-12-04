#Desenvolva um script que leia um número e exiba o dia correspondente da semana. (1-Domingo, 2-Segunda, etc.), se digitar outro valor deve aparecer: "Valor Inválido".

dia = int(input("Digite o número correspondente ao dia: "))
dias_da_semana = ["vazio","Domingo","Segunda-feira","Terça-feira","Quarta-feira","Quinta-feira","Sexta-feira","Sábado"]
if dia<=7 and dia >=1:
    print(dias_da_semana[dia])
else:
    print("Valor inválido")