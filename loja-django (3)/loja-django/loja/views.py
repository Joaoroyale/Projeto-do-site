# Views recebem o pedido do navegador (request) e devolvem uma página.
from django.shortcuts import render, get_object_or_404, redirect
from django.views.decorators.http import require_POST
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from .models import Produto


def index(request):
    produtos = Produto.objects.all()  # busca todos os produtos no banco
    return render(request, "loja/index.html", {"produtos": produtos})


def produto(request, produto_id):
    # busca o produto pelo id; se não existir, mostra erro 404
    produto = get_object_or_404(Produto, id=produto_id)
    return render(request, "loja/produto.html", {"produto": produto})


@require_POST  # só aceita envio de formulário (POST)
def adicionar(request, produto_id):
    produto = get_object_or_404(Produto, id=produto_id)  # confirma que existe
    carrinho = request.session.get("carrinho", {})  # carrinho da sessão
    chave = str(produto.id)  # as chaves da sessão precisam ser texto
    carrinho[chave] = carrinho.get(chave, 0) + 1  # soma 1 à quantidade
    request.session["carrinho"] = carrinho  # guarda de volta na sessão
    return redirect("loja:carrinho")  # vai para a página do carrinho


@require_POST
def remover(request, produto_id):
    carrinho = request.session.get("carrinho", {})
    carrinho.pop(str(produto_id), None)  # tira o item (sem erro se não existir)
    request.session["carrinho"] = carrinho
    return redirect("loja:carrinho")


def carrinho(request):
    dados = request.session.get("carrinho", {})  # {id_do_produto: quantidade}
    itens = []  # lista que será enviada ao template
    total = 0  # soma de todos os subtotais
    for produto_id, quantidade in dados.items():
        produto = Produto.objects.filter(id=produto_id).first()
        if produto is None:  # produto apagado do banco: ignora
            continue
        subtotal = produto.preco * quantidade  # preço x quantidade
        total += subtotal
        itens.append({"produto": produto, "quantidade": quantidade, "subtotal": subtotal})
    return render(request, "loja/carrinho.html", {"itens": itens, "total": total})


def finalizar(request):
    if request.method == "POST":  # só aceita o envio do formulário
        if not request.session.get("carrinho"):  # carrinho vazio: volta
            return redirect("loja:carrinho")
        nome = request.POST.get("nome", "").strip()
        whatsapp = request.POST.get("whatsapp", "").strip()
        request.session["carrinho"] = {}  # esvazia o carrinho
        return render(request, "loja/obrigado.html", {"nome": nome, "whatsapp": whatsapp})
    return redirect("loja:carrinho")  # se não veio de formulário, volta


def produtos(request):
    return render(request, "loja/produtos.html", {"produtos": Produto.objects.all()})


def sobre(request):
    return render(request, "loja/sobre.html")


def contato(request):
    return render(request, "loja/contato.html")


def entrar(request):
    # Formulário pronto do Django que confere usuário e senha
    form = AuthenticationForm(request, data=request.POST or None)
    if request.method == "POST" and form.is_valid():
        login(request, form.get_user())  # inicia a sessão do usuário
        return redirect("loja:index")
    return render(request, "loja/login.html", {"form": form, "modo": "entrar"})


def cadastrar(request):
    # Formulário pronto do Django para criar uma conta nova
    form = UserCreationForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        usuario = form.save()  # grava o usuário no banco
        login(request, usuario)  # já entra com a conta nova
        return redirect("loja:index")
    return render(request, "loja/login.html", {"form": form, "modo": "cadastrar"})


@require_POST
def sair(request):
    logout(request)  # encerra a sessão
    return redirect("loja:index")


# ===== Aba ADM: protegida por uma senha específica =====
from decimal import Decimal, InvalidOperation
from django.conf import settings
from django.contrib import messages


def adm(request):
    # Ainda não digitou a senha certa: mostra a tela de senha
    if not request.session.get("adm_ok"):
        erro = False
        if request.method == "POST" and "senha" in request.POST:
            if request.POST["senha"] == settings.ADM_SENHA:
                request.session["adm_ok"] = True  # libera a aba nesta sessão
                return redirect("loja:adm")
            erro = True
        return render(request, "loja/adm_senha.html", {"erro": erro})

    # Senha confirmada: salva os novos preços enviados no formulário
    if request.method == "POST":
        for produto in Produto.objects.all():
            valor = request.POST.get(f"preco_{produto.id}", "").replace(",", ".").strip()
            try:
                novo = Decimal(valor)
            except InvalidOperation:
                continue  # valor inválido: mantém o preço antigo
            if novo >= 0 and novo != produto.preco:
                produto.preco = novo
                produto.save()  # grava no banco -> a loja já mostra o novo preço
        messages.success(request, "Preços atualizados! A loja já mostra os novos valores.")
        return redirect("loja:adm")
    return render(request, "loja/adm.html", {"produtos": Produto.objects.all()})


@require_POST
def adm_sair(request):
    request.session.pop("adm_ok", None)
    return redirect("loja:index")
