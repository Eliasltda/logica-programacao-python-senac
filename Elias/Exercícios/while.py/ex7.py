#Faça um programa que leia e valide as seguintes informações: Nome: maior que 3 caracteres; Idade: entre 0 e 150; Salário: maior que zero; Sexo: 'f' ou 'm'; Estado Civil: 'solteiro', 'casado', 'viúvo', 'divorciado'
while True:
    # 1. Validação do Nome
    nome = input("Digite o nome (mais de 3 caracteres): ")
    if len(nome) > 3:
        break
    else:
        print("Erro: O nome deve ter mais de 3 caracteres.")

while True:
    # 2. Validação da Idade
    try:
        idade = int(input("Digite a idade (0 a 150): "))
        if 0 <= idade <= 150:
            break
        else:
            print("Erro: A idade deve estar entre 0 e 150.")
    except ValueError:
        print("Erro: Digite um número inteiro válido para idade.")

while True:
    # 3. Validação do Salário
    try:
        salario = float(input("Digite o salário (maior que zero): "))
        if salario > 0:
            break
        else:
            print("Erro: O salário deve ser maior que zero.")
    except ValueError:
        print("Erro: Digite um número válido para o salário.")

while True:
    # 4. Validação do Sexo
    sexo = input("Digite o sexo ('f' ou 'm'): ").lower()
    if sexo == 'f' or sexo == 'm':
        break
    else:
        print("Erro: Sexo inválido. Use 'f' ou 'm'.")

while True:
    # 5. Validação do Estado Civil
    estado_civil = input("Digite o estado civil (solteiro, casado, viúvo, divorciado): ").lower()
    if estado_civil in ['solteiro', 'casado', 'viúvo', 'divorciado']:
        break
    else:
        print("Erro: Estado civil inválido.")

print("\n--- Dados cadastrados com sucesso ---")
print(f"Nome: {nome}")
print(f"Idade: {idade}")
print(f"Salário: R$ {salario:.2f}")
print(f"Sexo: {sexo}")
print(f"Estado Civil: {estado_civil}")