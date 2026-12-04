#Implementar um programa para somar valores até o usuário digitar o valor 0.
soma= 0

while True:
    valor= int(input("Digite um número ou Zero para encerrar: "))

    if valor==0:
        break

    soma+=valor
print(f"a soma dos valores é {soma}")