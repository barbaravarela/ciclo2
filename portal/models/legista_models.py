from django.db import models
from django.utils import timezone

class Legista(models.Model):
    nome = models.CharField(max_length=20)
    sobrenome = models.CharField(max_length=20)
    email = models.EmailField()
    telefone = models.CharField(max_length=15)
    crm = models.CharField(max_length=20)
    especialidade = models.CharField(max_length=50)
    observacao = models.TextField(blank=True)
    criacao_data = models.DateTimeField(default=timezone.now)
    ativo = models.BooleanField(default=True)

    def __str__(self):
            return f'{self.nome} {self.sobrenome}'