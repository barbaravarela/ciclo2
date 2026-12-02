from django.db import models
from django.utils import timezone

class Falecido(models.Model):
    nome = models.CharField(max_length=20)
    sobrenome = models.CharField(max_length=20)
    sexo = models.CharField(
        max_length=1,
        choices=[
            ('F', 'Feminino'),
            ('M', 'Masculino'),
            ('O', 'Outro'),
        ]
    )
    cpf = models.CharField(max_length=11)
    data_nascimento = models.DateField()
    data_falecimento = models.DateField()
    idade = models.IntegerField()
    observacao = models.TextField(blank=True)
    criacao_data = models.DateTimeField(default=timezone.now)
    ativo = models.BooleanField(default=True)

    def __str__(self):
            return f'{self.nome} {self.sobrenome}'