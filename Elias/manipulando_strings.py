curso = "logica de programação"
#print(curso[10])#fatiamento de string

#print(len(curso)) #conta a quantidade de caracteres - analise de strings

#print(curso.replace("Java","logica de programação")) #substitui o valor da string - transforma a string

#colocar letras maiusculas / minusculas
print (curso.upper())
print (curso.lower())
print (curso.capitalize())#primeira letra é maiuscula
print (curso.strip())#remove espaço do inicio/fim
print (curso.split()) #divide a string em partes (palavras)['logica', 'de', 'programação']
"-".join(curso.split()) #'logica-de-programação'

print (curso.capitalize())