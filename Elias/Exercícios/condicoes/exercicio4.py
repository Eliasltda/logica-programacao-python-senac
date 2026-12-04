#Faça um programa que leia 4 notas de um aluno. Em seguida ele deve calcular a média do aluno e dar o seguinte resultado: "Aprovado", se a média for maior ou igual a seis; "Reprovado", se a média for menor que quatro; "Recuperação", se estiver entre quatro e seis; "Aprovado com Distinção", se a média for igual ou maior que nove.

n1 = float(input("Digite sua primeira nota: "))
n2 = float(input("Digite sua segunda nota: "))
n3 = float(input("Digite sua terceira nota: "))
n4 = float(input("Digite sua quarta nota: "))
media = (n1+n2+n3+n4)/4

if media<4:
    print("Reprovado")
elif media>=4 and media<6:
    print("Recuperação")
elif media>=6 and media<=8.9:
    print("Aprovado")
else:
    media>=9
    print("Aprovado com Distinção")