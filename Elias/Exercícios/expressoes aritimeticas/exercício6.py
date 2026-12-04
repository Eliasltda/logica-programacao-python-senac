#faça um algoritmo que solicite o preço de um produto e mostre o quanto ele custaria com 5% de desconto
Preço = float (input("digite o preço do produto: R$ "))
desconto = Preço * 0.05
preço_final = Preço - desconto
print (f"O produto custa R${Preço}\nE com o desconto de 5%: {preço_final} ")