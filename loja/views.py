from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Produto, Pedido

def index(request):
    produtos = Produto.objects.filter(disponivel=True)

    if request.method == 'POST':
        cliente_nome = request.POST.get('cliente_nome')
        telefone = request.POST.get('telefone')
        produto_id = request.POST.get('produto_id')
        quantidade = int(request.POST.get('quantidade', 1))
        tipo_entrega = request.POST.get('tipo_entrega')
        observacao = request.POST.get('observacao', '')

        produto = Produto.objects.get(id=produto_id)
        Pedido.objects.create(
            cliente_nome=cliente_nome,
            telefone=telefone,
            produto=produto,
            quantidade=quantidade,
            tipo_entrega=tipo_entrega,
            observacao=observacao
        )
        messages.success(request, f'Pedido de {quantidade}x {produto.nome} realizado com sucesso! Evite filas retirando no balcão expresso.')
        return redirect('index')

    return render(request, 'loja/index.html', {'produtos': produtos})