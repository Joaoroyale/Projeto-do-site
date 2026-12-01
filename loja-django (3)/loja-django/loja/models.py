# Cada classe deste arquivo vira uma tabela no banco de dados.
from django.db import models


class Produto(models.Model):
    nome = models.CharField(max_length=100)  # texto curto (até 100 letras)
    descricao = models.TextField()  # texto longo
    preco = models.DecimalField(max_digits=8, decimal_places=2)  # ex.: 4.50
    # caminho da imagem dentro da pasta static
    imagem = models.CharField(max_length=200, help_text="Ex.: loja/img/produto1.jpg")

    def __str__(self):
        return self.nome  # como o produto aparece escrito no admin
