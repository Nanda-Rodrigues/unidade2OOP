class carro:
    def __init__(self, marca, modelo, ano, cor):
        self.marca = marca
        self.modelo = modelo
        self.ano = ano
        self.cor = cor
    
    def mostrar_info(self):
        return f"Marca: {self.marca}, Modelo: {self.modelo}, Ano: {self.ano}, Cor: {self.cor}"

carro1 = carro("Toyota", "Corolla", 2022, "Prata")
carro2 = carro("Honda", "Civic", 2023, "Preto")

print("exercicio 1 OOP")
print("====== CARROS ======")
print(carro1.mostrar_info())
print(carro2.mostrar_info())
print()
