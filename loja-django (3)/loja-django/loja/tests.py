from django.test import TestCase
from .models import Produto


class AdmTests(TestCase):
    def setUp(self):
        self.p = Produto.objects.create(nome="Suco", descricao="x", preco="5.00", imagem="loja/img/energetico.jfif")

    def test_senha_errada_nao_entra(self):
        r = self.client.post("/adm/", {"senha": "errada"})
        self.assertContains(r, "Senha incorreta")
        self.client.post("/adm/", {f"preco_{self.p.id}": "1.00"})
        self.p.refresh_from_db()
        self.assertEqual(str(self.p.preco), "5.00")

    def test_mudar_preco_no_adm_muda_na_loja(self):
        self.client.post("/adm/", {"senha": "adegajp2026"})
        self.client.post("/adm/", {f"preco_{self.p.id}": "7.25"})
        r = self.client.get(f"/produto/{self.p.id}/")
        self.assertContains(r, "7,25" if "7,25" in r.content.decode() else "7.25")
