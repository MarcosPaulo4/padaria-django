from django.contrib import admin

from .models import Categoria, ItemPedido, Pedido, Produto


class ItemInline(admin.TabularInline):
    model = ItemPedido
    extra = 0


@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = ('id', 'nome', 'telefone', 'tipo', 'horario_retirada', 'status', 'criado_em')
    list_filter = ('status', 'tipo')
    list_editable = ('status',)
    search_fields = ('nome', 'telefone')
    inlines = [ItemInline]


@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ('nome', 'categoria', 'preco', 'disponivel')
    list_filter = ('categoria', 'disponivel')
    list_editable = ('preco', 'disponivel')
    search_fields = ('nome',)


admin.site.register(Categoria)
