# Desenvolva um script que leia 2 números e pergunte ao usuário qual operação ele deseja realizar adição, subtração, divisão ou multiplicação. O programa deve mostrar o resultado, informando se ele é par ou ímpar e positivo ou negativo.

n1 = float(input("Digite o primeiro número: "))
n2 = float(input("Digite o segundo número: "))
lista_operacao = ["0","1","2","3","4"] 
op = input("qual operação deseja realizar?(digite 1 para adição, 2 para subtração, 3 para divisão ou 4 para multiplicação):")

if op == "1":
    result = n1 + n2
    print(f"Resultado: {result}")
    
    if result % 1!= 0:
        print("Número Decimal")
    elif result % 2 == 0:
        print("Par")
    else:
        print("Ímpar")
    
    if result > 0:
        print("Número Positivo")
    elif result < 0:
        print("Número Negativo")
    else:
        print("Neutro (Zero)")

elif op == "2":
    result2 = n1 - n2
    print(f"Resultado: {result2}")
    if result2 % 1 != 0:
        print("Número Decimal")
    elif result2 % 2 == 0:
        print("Par")
    else:
        print("Ímpar")
    
    if result2 > 0:
        print("Número Positivo")
    elif result2 < 0:
        print("Número Negativo")
    else:
        print(" Neutro (Zero)")

elif op == "3":
    
    if n2 == 0:
        print("Erro: Não é possível dividir por zero!")
    else:
        result3 = n1 / n2
        print(f"Resultado: {result3:.2f}")
        if result3 % 1 != 0:
            print("Número Decimal")
        elif result3 % 2 == 0:
            print("Par")
        else:
            print("Ímpar")
        
        if result3 > 0:
            print("Número Positivo")
        elif result3 < 0:
            print("Número Negativo")
        else:
            print("Neutro (Zero)")

elif op == "4":
    result4 = n1 * n2
    print(f"Resultado: {result4:.2f}")
    if result4 % 1 != 0:
        print("Número Decimal")
    elif result4 % 2 == 0:
        print("Par")
    else:
        print("Ímpar")
    
    if result4 > 0:
        print("Número Positivo")
    elif result4 < 0:
        print("Número Negativo")
    else:
        print("Neutro (Zero)")
    
    if n2 == 0 or n1 == 0:
        print("Nota: Qualquer número vezes zero é zero.")

else:
    print("Operação Inválida!")