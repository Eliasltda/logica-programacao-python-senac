#Faça um script que leia uma letra e informe se é vogal ou consoante. Deve-se considerar letras maiúsculas e minúsculas.

letra = input("Digite uma letra: ")
lt = letra.lower()

if lt =='a' or lt=='e' or lt=='i'or lt=='o'or lt=='u':
    print(f"A letra {letra} é uma vogal")
else:
    print(f"A letra {letra} é uma consoante")