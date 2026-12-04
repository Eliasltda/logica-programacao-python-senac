def mostrar_menu():
    print("""\n==== CAIXA ELETRÔNICO =====\n
          1 - Consultar Saldo\n
          2 - Depositar\n
          3 - Sacar\n
          4 - Sair """)
def consultar_saldo(saldo):
    print(f"Seu saldo atual é {saldo:.2f}")

def depositar (deposito):
    valor = float (input("Digite o valor para depósito: R$ "))
    if valor >0:
        deposito += valor
        print("Depósito realizado com sucesso!")
    else:
        print("Valor inválido!")
    
    return deposito

def sacar(saque):
    valor= float(input("Digite o valor para saque: R$ "))
    if valor>saque:
        print("Saldo insuficiente")
    elif valor <=0:
        print("Valor inválido!")
    else:
        saque-=valor
        print("Saque realizado com sucesso")
    return saque

def principal():
    saldo= 0
    while True:
        mostrar_menu()
        op= input("Escolha a opção: ")
        if op== "1":
            consultar_saldo(saldo)
        elif op =="2":
            saldo = depositar(saldo)
        if op == "3":
            saldo = sacar (saldo)
        if op== "4:":
            print("Sair")
            break
principal()
