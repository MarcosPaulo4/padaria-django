# 🥖 Padaria Online (Django)

Site de pedidos online para padaria, desenvolvido com **Django** como trabalho
da disciplina de desenvolvimento web.

## Problema que o site resolve
- **Filas longas:** o cliente monta o pedido pelo site e escolhe um horário de retirada.
- **Deslocamento até a padaria:** o cliente pode optar por entrega.
- **Gestão:** a diretora acompanha e atualiza o status dos pedidos pelo painel administrativo.

## Funcionalidades
- Cardápio com filtro por categoria
- Carrinho de compras (adicionar, diminuir, remover)
- Finalização com validação (endereço para entrega, horário entre 06:00 e 20:00 para retirada)
- Tela de confirmação do pedido
- Painel admin: produtos, categorias e pedidos (com filtro e alteração de status)

## Como rodar

```bash
# 1. Criar e ativar o ambiente virtual
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate

# 2. Instalar dependências
pip install -r requirements.txt

# 3. Criar o banco de dados
python manage.py makemigrations
python manage.py migrate

# 4. Criar o usuário administrador
python manage.py createsuperuser

# 5. (Opcional) Cadastrar produtos de exemplo
python manage.py popular

# 6. Iniciar o servidor
python manage.py runserver
```

- Site: http://127.0.0.1:8000/
- Painel admin: http://127.0.0.1:8000/admin/

## Estrutura

```
config/   configurações do projeto (settings, urls)
loja/     aplicação principal (models, views, forms, templates)
```

## Tecnologias
Python · Django · SQLite · HTML/CSS
