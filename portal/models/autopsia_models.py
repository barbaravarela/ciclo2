from django.db import models

from portal.models.legista_models import Legista
from portal.models.falecido_models import Falecido

class Autopsia(models.Model):
    legista_id = models.ForeignKey(Legista, on_delete=models.CASCADE)
    falecido_id = models.ForeignKey(Falecido, on_delete=models.CASCADE)
    local = models.CharField(max_length=100)
    data_inicio = models.DateField()
    data_fim = models.DateField()
    causa_morte = models.CharField(max_length=100)
    hora_obito = models.TimeField()
    classificacao = models.CharField(
        default='I',
        max_length=1,
        choices=[
            ('I', 'Indeterminada'),
            ('N', 'Natural'),
            ('A', 'Acidental'),
            ('S', 'Suicídio'),
            ('H', 'Homicídio'),
        ]
    )
    relatorio = models.TextField()