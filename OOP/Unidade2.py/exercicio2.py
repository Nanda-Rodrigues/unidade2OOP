class Livro:
    def __init__(self, titulo, autor, ano_publicacao, preco):
        self.titulo = titulo
        self.autor = autor
        self.ano_publicacao = ano_publicacao
        self.preco = preco
    
    def mostrar_info(self):
        return f"Título: {self.titulo} ({self.ano_publicacao}), Preço: R${self.preco:.2f}"


livro1 = Livro("Dom Casmurro", "Machado de Assis", 1899, 45.90)
livro2 = Livro("1984", "George Orwell", 1949, 39.50)

print("exercicio 2 OOP")
print("====== LIVROS ======")
print(livro1.mostrar_info())
print(livro2.mostrar_info())
