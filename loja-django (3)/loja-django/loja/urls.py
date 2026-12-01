# Aqui ligamos cada endereço (URL) a uma view.
from django.urls import path
from . import views  # o ponto significa "desta pasta"

app_name = "loja"  # usado nos templates: {% url 'loja:index' %}

urlpatterns = [
    path("", views.index, name="index"),
    # <int:produto_id> captura um número da URL e entrega para a view
    path("produto/<int:produto_id>/", views.produto, name="produto"),
    path("produtos/", views.produtos, name="produtos"),
    path("sobre/", views.sobre, name="sobre"),
    path("contato/", views.contato, name="contato"),
    path("carrinho/", views.carrinho, name="carrinho"),
    path("adicionar/<int:produto_id>/", views.adicionar, name="adicionar"),
    path("remover/<int:produto_id>/", views.remover, name="remover"),
    path("login/", views.entrar, name="login"),
    path("cadastro/", views.cadastrar, name="cadastro"),
    path("sair/", views.sair, name="sair"),
    path("adm/", views.adm, name="adm"),
    path("adm/sair/", views.adm_sair, name="adm_sair"),
    path("finalizar/", views.finalizar, name="finalizar"),
]
