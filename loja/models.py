from django.db import models

class Categoria(models.Model):
    nome = models.CharField(max_length=100)

    def __str__(self):
        return self.nome

class Produto(models.Model):
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE)
    nome = models.CharField(max_length=100)
    descricao = models.TextField(blank=True)
    preco = models.DecimalField(max_digits=6, decimal_places=2)
    disponivel = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.nome} - R$ {self.preco}"

class Pedido(models.Model):
    OPCOES_ENTREGA = [
        ('RETIRADA', 'Retirada Rápida na Loja (Sem Fila)'),
        ('DELIVERY', 'Entrega em Domicílio'),
    ]
    cliente_nome = models.CharField(max_length=150, verbose_name="Nome do Cliente")
    telefone = models.CharField(max_length=20, verbose_name="Telefone/WhatsApp")
    produto = models.ForeignKey(Produto, on_delete=models.CASCADE)
    quantidade = models.PositiveIntegerField(default=1)
    tipo_entrega = models.CharField(max_length=10, choices=OPCOES_ENTREGA, default='RETIRADA')
    observacao = models.CharField(max_length=255, blank=True, verbose_name="Observação (ex: horário de retirada)")
    data_pedido = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Pedido #{self.id} | {self.cliente_nome} ({self.get_tipo_entrega_display()})"