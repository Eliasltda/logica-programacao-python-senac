#7. Escreva um programa que solicite ao usuário a quantidade de dias, horas, minutos e segundos. Em seguida, converta tudo para segundos e exiba o resultado total.

Dia = int(input("Digite uma quantidade de dias: "))
Horas = int(input("Digite uma quantidade de horas: "))
Minutos = int(input("Digite uma quantidade de minutos: "))
segundos = int(input("Digite uma quantidade de segundos: "))
Total_em_segundos = (86400 * Dia) + (3600 * Horas) + (60 * Minutos) + segundos

print (f"O total em segundos é: {Total_em_segundos}")