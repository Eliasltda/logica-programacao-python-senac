idade = 4

if idade>=18 and idade<60:
    print("Você é adulto")

elif idade<18 and idade>=14: #As 2 condições devem ser verdadeiras
    print("Você é adolescente")

elif idade>=60 or idade<80: #Apenas 01 condição deve ser verdadeira
    print("Você é idoso")
else:
    print("Você é criança")


nome = input("Digite seu nome: ")

if nome == "João":
    print("Malhe também as pernas")

elif nome == "Caua":
    print("Você calculou a media errada")
else:
    print("Não conheço você")