class Anuncio:
    def __init__(self, titulo: str, categoria: str, preco: float, descricao: str = ""):
        self.titulo = titulo
        self.categoria = categoria
        self.preco = preco
        self.descricao = descricao
        self.status = "rascunho"

    def aprovar(self):
        if len(self.titulo.strip()) < 5:
            raise ValueError("O título deve ter no mínimo 5 caracteres.")
        if self.categoria.strip() == "":
            raise ValueError("Preencha a categoria.")
        if self.preco <= 0:
            raise ValueError("Digite um preço válido.")
        
        self.status = "publicado"

    def aplicar_desconto(self, percentual: float):
        if percentual < 1 or percentual > 90:
            raise ValueError("Desconto inválido, informe um percentual entre 1 e 90.")

        valor_desconto = self.preco * (percentual/100)
        self.preco = round(self.preco - valor_desconto, 2)

    def editar_preco(self, novo_preco: float):
        if novo_preco <= 0:
            raise ValueError("Valor inválido, digite um valor acima de 0.")

        self.preco = round(novo_preco, 2)

    def __str__(self):
        return f"[{self.status.upper()}] {self.titulo} - R${self.preco} ({self.categoria})"