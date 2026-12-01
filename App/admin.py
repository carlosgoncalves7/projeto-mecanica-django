from django.contrib import admin

# Register your models here.

from .models import Marca, Veiculo, Orcamento, StatusOrcamento, OrcamentoPeca
from . import models
@admin.register(models.Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ('nome', 'email','cpf','telefone')

@admin.register(models.Mecanico)
class MecanicoAdmin(admin.ModelAdmin):
    list_display = ('nome', 'cpf', 'telefone')

@admin.register(models.Marca)
class MarcaAdmin(admin.ModelAdmin):
    list_display = ('nome',)

@admin.register(models.Veiculo)
class VeiculoAdmin(admin.ModelAdmin):
    list_display = ('placa','marca','modelo', 'proprietario','quilometragem','tipo_veiculo','status', 'ano_fabricacao', 'ano_modelo', 'cor')

@admin.register(models.Peca)
class PecaAdmin(admin.ModelAdmin):
    list_display = ('nome','custo','estoque', 'valor_venda','estoque_minimo','estoque_maximo','unidade_medida')

# @admin.register(Peca)
# class PecaAdmin(admin.ModelAdmin):
#     list_display = ('nome', 'valor','quantidade', 'status')


# 1. Criar o Inline para a tabela intermédia
class OrcamentoPecasInline(admin.TabularInline):
    model = OrcamentoPeca
    extra = 1  # Quantas linhas vazias aparecem por defeito para preencher
@admin.register(models.Orcamento)
class OrcamentoAdmin(admin.ModelAdmin):
    # Quando abrir um orçamento no Admin, vera grelha para adicionar peças!
    inlines = [OrcamentoPecasInline]
# Registar a Peça e o Serviço normalmente

@admin.register(models.StatusOrcamento)
class StatusOrcamentoAdmin(admin.ModelAdmin):
    list_display = ('descricao',)