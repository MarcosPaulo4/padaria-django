from decimal import Decimal

from django.core.management.base import BaseCommand

from loja.models import Categoria, Produto

DADOS = {
    'Pães': [
        ('Pão francês (un.)', 'Crocante por fora, macio por dentro. Saindo toda hora.', '0.80'),
        ('Pão de forma', 'Fatiado, ideal para o café da manhã.', '9.50'),
        ('Pão de queijo (un.)', 'Assado na hora, com queijo minas.', '3.50'),
        ('Baguete', 'Casca crocante e miolo leve.', '7.00'),
    ],
    'Doces': [
        ('Bolo de cenoura (fatia)', 'Com cobertura de chocolate.', '8.00'),
        ('Sonho de creme', 'Recheio cremoso de baunilha.', '6.50'),
        ('Brigadeiro', 'Feito com chocolate de verdade.', '3.00'),
    ],
    'Bebidas': [
        ('Café coado (xícara)', 'Café fresco, passado na hora.', '4.00'),
        ('Suco de laranja 300 ml', 'Natural, sem açúcar.', '7.50'),
        ('Leite com chocolate', 'Gelado ou quente.', '5.00'),
    ],
}


class Command(BaseCommand):
    help = 'Cadastra categorias e produtos de exemplo para testar o site.'

    def handle(self, *args, **options):
        criados = 0
        for nome_cat, produtos in DADOS.items():
            categoria, _ = Categoria.objects.get_or_create(nome=nome_cat)
            for nome, descricao, preco in produtos:
                _, novo = Produto.objects.get_or_create(
                    categoria=categoria,
                    nome=nome,
                    defaults={'descricao': descricao, 'preco': Decimal(preco)},
                )
                criados += int(novo)
        self.stdout.write(self.style.SUCCESS(f'{criados} produto(s) de exemplo cadastrado(s).'))
