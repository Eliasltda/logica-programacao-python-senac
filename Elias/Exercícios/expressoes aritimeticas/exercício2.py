#crie um algoritmo que peça um número inteiro ao usuário e exiba o dobro, o triplo e a raiz quadrada dele

número = int(input("Digite um número inteiro: "))
dobro = número *2
triplo = número *3
raiz = número **0.5

print (f"dobro: {dobro}\ntriplo: {triplo}\nRaiz Quadrada: {raiz:.2}")