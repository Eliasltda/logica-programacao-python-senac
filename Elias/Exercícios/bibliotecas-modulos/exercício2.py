#Crie um programa que solicite ao usuário os valores dos dois catetos de um triângulo retângulo: o cateto oposto e o cateto adjacente. Em seguida, calcule o valor da hipotenusa usando o Teorema de Pitágoras e exiba o resultado na tela.

import math
cateto_oposto = float(input("Digite a medida do Cateto Oposto: "))
cateto_adjacente = float(input("Digite a medida do Cateto Adjacente: "))
hipotenusa = math.hypot(cateto_adjacente,cateto_oposto)
print(f"A hipotenusa é:{hipotenusa:.2f}")