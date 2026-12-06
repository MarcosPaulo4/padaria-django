from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render

from .forms import PedidoForm
from .models import Categoria, ItemPedido, Pedido, Produto


def home(request):
    """Cardápio com filtro por categoria."""
    categoria_id = request.GET.get('categoria')
    produtos = Produto.objects.filter(disponivel=True).select_related('categoria')
    if categoria_id and categoria_id.isdigit():
        produtos = produtos.filter(categoria_id=categoria_id)
    contexto = {
        'produtos': produtos,
        'categorias': Categoria.objects.all(),
        'categoria_ativa': categoria_id,
    }
    return render(request, 'loja/home.html', contexto)


def adicionar(request, produto_id):
    produto = get_object_or_404(Produto, id=produto_id, disponivel=True)
    carrinho = request.session.get('carrinho', {})
    chave = str(produto.id)
    carrinho[chave] = carrinho.get(chave, 0) + 1
    request.session['carrinho'] = carrinho
    return redirect('carrinho')


def diminuir(request, produto_id):
    carrinho = request.session.get('carrinho', {})
    chave = str(produto_id)
    if chave in carrinho:
        carrinho[chave] -= 1
        if carrinho[chave] <= 0:
            del carrinho[chave]
    request.session['carrinho'] = carrinho
    return redirect('carrinho')


def remover(request, produto_id):
    carrinho = request.session.get('carrinho', {})
    carrinho.pop(str(produto_id), None)
    request.session['carrinho'] = carrinho
    return redirect('carrinho')


def _itens_carrinho(request):
    """Monta a lista de itens e o total a partir da sessão."""
    carrinho = request.session.get('carrinho', {})
    itens, total = [], 0
    for pid, qtd in carrinho.items():
        produto = Produto.objects.filter(id=pid, disponivel=True).first()
        if produto is None:  # produto removido ou indisponível
            continue
        subtotal = produto.preco * qtd
        total += subtotal
        itens.append({'produto': produto, 'qtd': qtd, 'subtotal': subtotal})
    return itens, total


def carrinho(request):
    itens, total = _itens_carrinho(request)
    return render(request, 'loja/carrinho.html', {'itens': itens, 'total': total})


def finalizar(request):
    itens, total = _itens_carrinho(request)
    if not itens:
        return redirect('home')

    form = PedidoForm(request.POST or None)
    if form.is_valid():
        with transaction.atomic():
            pedido = form.save()
            for item in itens:
                ItemPedido.objects.create(
                    pedido=pedido,
                    produto=item['produto'],
                    quantidade=item['qtd'],
                    preco_unitario=item['produto'].preco,
                )
        request.session['carrinho'] = {}
        return redirect('confirmacao', pedido.id)

    return render(request, 'loja/finalizar.html',
                  {'form': form, 'itens': itens, 'total': total})


def confirmacao(request, pedido_id):
    pedido = get_object_or_404(Pedido, id=pedido_id)
    return render(request, 'loja/confirmacao.html', {'pedido': pedido})
