#Desenvolva um algoritmo que leia o valor de um produto e o número de parcelas. Mostre o valor de cada parcela sem juros

Produto = float (input("Digite o valor do produto: "))
Parcelas = int(input("Digite o número de parcelas: "))
Valor_parcela = Produto / Parcelas

print (f"O valor de cada parcela é: R$: {Valor_parcela}")