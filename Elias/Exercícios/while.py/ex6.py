# Faça um programa que receba vários números inteiros repetidamente. Se o número digitado não for primo, o programa deverá mostrar a mensagem "não é primo". Caso contrário o programa deve encerrar, mostrando no final do código qual o número primo digitado.

while True:
    try:
        # Recebe o número do usuário
        num = int(input("Digite um número inteiro: "))
        
        # Um número primo é um número natural maior que 1
        if num <= 1:
            print("não é primo")
            continue # Volta para o início do while
            
        # Verifica se é primo
        eh_primo = True
        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                eh_primo = False
                break # Encontra um divisor, não é primo
        
        if eh_primo:
            print(f"O programa encerrou! O número primo digitado foi: {num}")
            break # Encerra o loop while
        else:
            print("não é primo")
            
    except ValueError:
        print("Entrada inválida. Digite um número inteiro.")