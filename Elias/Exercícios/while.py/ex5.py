# Faça um algoritmo estruturado que leia uma quantidade não determinada de números
# positivos. Calcule a quantidade de números pares e ímpares, a média de valores pares e a média
# geral dos números lidos. O número que encerrará a leitura será zero.

qtd_pares = 0
qtd_impares = 0
soma_pares = 0
soma_geral = 0
total_numeros = 0

print("Digite números positivos (digite 0 para encerrar):")

while True:
    try:
        num = int(input("Digite um número: "))
        
        # Condição de parada
        if num == 0:
            break
            
        # Considerar apenas números positivos conforme enunciado
        if num < 0:
            print("Por favor, digite apenas números positivos.")
            continue
            
        # Processamento
        total_numeros += 1
        soma_geral += num
        
        # Verificação de par ou ímpar
        if num % 2 == 0:
            qtd_pares += 1
            soma_pares += num
        else:
            qtd_impares += 1
            
    except ValueError:
        print("Entrada inválida. Digite um número inteiro.")

# Cálculo e exibição dos resultados
print("\n--- Resultados ---")
print(f"Quantidade de pares: {qtd_pares}")
print(f"Quantidade de ímpares: {qtd_impares}")

if qtd_pares > 0:
    print(f"Média dos pares: {soma_pares / qtd_pares:.2f}")
else:
    print("Média dos pares: N/A (nenhum par digitado)")

if total_numeros > 0:
    print(f"Média geral: {soma_geral / total_numeros:.2f}")
else:
    print("Nenhum número foi digitado.")