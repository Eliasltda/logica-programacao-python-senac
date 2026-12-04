#3. Faça um script que pergunte o horário e imprima a mensagem: "Bom dia", "Boa tarde" ou "Boa noite".
horario = float(input("Digite o horário (apenas números e em modo 24h): "))
#min = float(input("Digite o minuto: "))
if horario<12:
    print("Bom dia!")
elif horario >=12 and horario <=18:
    print("Boa tarde!")

elif horario >=18 and  horario <=24:
    print("Boa noite!")
elif horario<0 or horario >23:
    print("Horário inválido")
else:
    print("horario indefinido")