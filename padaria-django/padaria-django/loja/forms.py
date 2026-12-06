from datetime import time

from django import forms

from .models import Pedido

ABRE = time(6, 0)
FECHA = time(20, 0)


class PedidoForm(forms.ModelForm):
    class Meta:
        model = Pedido
        fields = ['nome', 'telefone', 'tipo', 'endereco', 'horario_retirada']
        labels = {
            'nome': 'Seu nome',
            'telefone': 'Telefone / WhatsApp',
            'tipo': 'Como deseja receber?',
            'endereco': 'Endereço (somente entrega)',
            'horario_retirada': 'Horário de retirada (somente retirada)',
        }
        widgets = {
            'horario_retirada': forms.TimeInput(attrs={'type': 'time'}),
        }

    def clean(self):
        dados = super().clean()
        tipo = dados.get('tipo')
        horario = dados.get('horario_retirada')

        if tipo == 'entrega' and not dados.get('endereco'):
            self.add_error('endereco', 'Informe o endereço para entrega.')

        if tipo == 'retirada':
            if not horario:
                self.add_error('horario_retirada', 'Escolha o horário de retirada.')
            elif not (ABRE <= horario <= FECHA):
                self.add_error(
                    'horario_retirada',
                    'A padaria funciona das 06:00 às 20:00. Escolha um horário nesse período.',
                )
        return dados
