def carrinho_qtd(request):
    """Disponibiliza a quantidade de itens do carrinho em todos os templates."""
    carrinho = request.session.get('carrinho', {})
    return {'carrinho_qtd': sum(carrinho.values())}
