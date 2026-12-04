import time,os
armazenar = [] #declarando a lista

def menu():
    print("\n=== MENU ===")
    print("1 - Cadastrar")
    print("2 - Excluir Todos")
    print("3 - Exibir relatório")
    print("0 - Sair")
    return input("Escolha uma opção: ")

def cadastrar():
    while True:
        nome = input("Digite o nome (pelo menos 3 letras): ")
        if len(nome) >= 3:
            break
        print("Nome muito curto; digite novamente")

    while True:
        cpf = input("Digite seu CPF com 11 dígitos: ")
        if len(cpf) != 11:
            print("CPF inválido!")
        else:
            break

    while True:
        data_nasc = input("Digite sua data de nascimento (dd/mm/aaaa): ")
        if len(data_nasc) != 8:
            print("Data inválida! Digite 8 números.")
        else:
            break

    
    while True:
        estados = ["Vazio", "Casado", "Divorciado", "Solteiro", "Viúvo"]
        print("1 - Casado\n2 - Divorciado\n3 - Solteiro\n4 - Viúvo") 
        est_civil = int(input("Digite o número correspondente: "))
        if 1 <= est_civil <= 4:
            estado_civil_selecionado = estados[est_civil]
            break
        else:
            print("Opção inválida! Escolha de 1 a 4.")
    usuario = {
        "nome": nome,
        "cpf": cpf,
        "data": data_nasc,
        "estado_civil": estado_civil_selecionado
    }
    armazenar.append(usuario)
    print(f"{nome} cadastrado com sucesso!")

def exibir_relatorio():
    print("\n=== RELATÓRIO ===")
    if not armazenar:
        print("Nenhum cadastro encontrado.")
    else:
        for pessoa in armazenar:
            print(f"Nome: {pessoa}'nome' / CPF: {pessoa}'cpf' / Estado Civil: {pessoa}'estado_civil'")

def excluir():
    armazenar.clear()
    print("Todos os dados foram excluídos!")
    time.sleep(5)
    os.system('cls')

while True:
    opcao = menu()
    if opcao == '1':
        cadastrar()
    elif opcao == '2':
        excluir()
    elif opcao == '3':
        exibir_relatorio()
    elif opcao == '0':
        print("obrigado")
        break
    else:
        print("Opção inválida!")