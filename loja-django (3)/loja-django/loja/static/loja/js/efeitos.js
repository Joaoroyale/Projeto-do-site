// Efeitos visuais da Adega do JP
const $ = (id) => document.getElementById(id);

// Cabeçalho muda ao rolar + barra de progresso + atalho
window.addEventListener("scroll", () => {
    const h = document.documentElement;
    $("cabecalho").classList.toggle("rolando", h.scrollTop > 20);
    $("progresso").style.width = (h.scrollTop / (h.scrollHeight - h.clientHeight || 1)) * 100 + "%";
});

// Menu do celular
$("menu-botao").addEventListener("click", (e) => {
    const aberto = $("navegacao").classList.toggle("aberto");
    e.currentTarget.setAttribute("aria-expanded", aberto);
});

// Aba de atalhos (botão ⚡ ou tecla A)
function alternarAtalho() {
    const aberto = $("atalho-painel").classList.toggle("aberto");
    $("atalho-botao").classList.toggle("aberto", aberto);
    $("atalho-botao").setAttribute("aria-expanded", aberto);
}
$("atalho-botao").addEventListener("click", alternarAtalho);
document.addEventListener("keydown", (e) => {
    if (["INPUT", "TEXTAREA"].includes(e.target.tagName)) return;
    if (e.key.toLowerCase() === "a") alternarAtalho();
    if (e.key === "Escape" && $("atalho-painel").classList.contains("aberto")) alternarAtalho();
});
$("voltar-topo").addEventListener("click", () => { window.scrollTo({ top: 0 }); alternarAtalho(); });

// Elementos aparecem ao rolar
const observador = new IntersectionObserver((itens) => {
    itens.forEach((item) => {
        if (!item.isIntersecting) return;
        item.target.classList.add("visivel");
        const n = item.target.querySelector("[data-contar]");
        if (n) contar(n);
        observador.unobserve(item.target);
    });
}, { threshold: 0.15 });
document.querySelectorAll(".revelar").forEach((el, i) => {
    el.style.transitionDelay = (i % 4) * 90 + "ms";
    observador.observe(el);
});

// Números que sobem até o valor
function contar(el) {
    const fim = +el.dataset.contar; let atual = 0;
    const passo = Math.max(1, Math.ceil(fim / 40));
    const t = setInterval(() => {
        atual = Math.min(fim, atual + passo); el.textContent = atual;
        if (atual >= fim) clearInterval(t);
    }, 25);
}

// Busca de produtos
const busca = $("busca");
if (busca) busca.addEventListener("input", () => {
    const termo = busca.value.toLowerCase(); let achou = 0;
    document.querySelectorAll("#lista-produtos .produto").forEach((card) => {
        const ok = card.querySelector("h3").textContent.toLowerCase().includes(termo);
        card.hidden = !ok; if (ok) achou++;
    });
    $("sem-resultado").hidden = achou > 0;
});
