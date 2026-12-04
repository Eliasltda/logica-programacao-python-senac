#Faça um programa que receba um número decimal digitado pelo usuário e exiba a sua parte inteira (ou seja, sem a parte decimal).

import math

numero_decimal = float(input("Digite um número decimal: "))

print (math.trunc(numero_decimal))