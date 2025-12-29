from django.contrib import admin
from .models import Carro


@admin.register(Carro)
class CarroAdmin(admin.ModelAdmin):
    list_display = ('marca', 'modelo', 'ano', 'placa', 'cor', 'tipo_combustivel', 'valor', 'data_cadastro')
    list_filter = ('marca', 'ano', 'tipo_combustivel', 'data_cadastro')
    search_fields = ('marca', 'modelo', 'placa', 'chassi')
    readonly_fields = ('data_cadastro', 'data_atualizacao')
    fieldsets = (
        ('Informações Básicas', {
            'fields': ('marca', 'modelo', 'ano', 'cor')
        }),
        ('Documentação', {
            'fields': ('placa', 'chassi')
        }),
        ('Especificações', {
            'fields': ('tipo_combustivel', 'valor')
        }),
        ('Datas', {
            'fields': ('data_cadastro', 'data_atualizacao')
        }),
    )
