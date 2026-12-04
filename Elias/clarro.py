# class Pessoa:
#     def __init__(self,nome,idade):
#         self.nome= nome #self.nome é o atributo / 'nome' é o parametro da função __init__
#         self.idade= idade

#     def falar(self):
#         print(f"olá meu nome é {self.nome} e tenho {self.idade} anos")

# p1 = Pessoa("Miguelito",28)#Instanciando / criando o objeto 'p1'

# p1.falar()

class Veiculo:
    def __init__(self,marca,modelo):
        self.marca=marca
        self.modelo= modelo

    def mostrar_inform(self):
        print(f"Marca: {self.marca}\nModelo: {self.modelo}")

    def acelerar(self):
        print(f"O veículo {self.modelo} está acelerando")

v1= Veiculo ("Toyota","Etios")

v1.mostrar_inform()