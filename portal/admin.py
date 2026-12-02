from django.contrib import admin
from portal import models

# Legista
@admin.register(models.Legista)
class LegistaAdmin(admin.ModelAdmin):
    list_display = ('id', 'nome', 'sobrenome', 'email', 'telefone', 'crm', 'especialidade', 'ativo',)

# Falecido
@admin.register(models.Falecido)
class FalecidoAdmin(admin.ModelAdmin):
    list_display = ('id', 'nome', 'sobrenome', 'sexo', 'cpf', 'data_nascimento', 'data_falecimento', 'idade', 'ativo',)

# Autópsia
@admin.register(models.Autopsia)
class AutopsiaAdmin(admin.ModelAdmin):
    list_display = ('id', 'legista_id', 'falecido_id', 'local', 'data_inicio', 'data_fim', 'causa_morte', 'hora_obito', 'classificacao', 'relatorio',)
    