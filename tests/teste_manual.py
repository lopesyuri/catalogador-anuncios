from app.models.anuncio import Anuncio

anuncio_1 = Anuncio("Bicicleta", "Locomoção", 850)
print("Inicial:", anuncio_1)

anuncio_1.aplicar_desconto(10)
print("Com 10% de desconto:", anuncio_1)

anuncio_1.editar_preco(750.0)
anuncio_1.aprovar()
print("Editado e aprovado:", anuncio_1)

print("-" * 40)

anuncio_invalido = Anuncio("Oi", "Locomoção", -50.0)
try:
    anuncio_invalido.aprovar()
except ValueError as erro:
    print(f"Bloqueado corretamente: {erro}")

try:
    anuncio_1.aplicar_desconto(95)
except ValueError as erro:
    print(f"Desconto bloqueado corretamente: {erro}")
