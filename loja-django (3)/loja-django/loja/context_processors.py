# Deixa a quantidade de itens do carrinho disponível em todas as páginas.
def carrinho(request):
    return {"qtd_carrinho": sum(request.session.get("carrinho", {}).values())}
