from django.db import models


class Carro(models.Model):
    """Modelo para cadastro de carros"""
    
    TIPO_COMBUSTIVEL = [
        ('gasolina', 'Gasolina'),
        ('etanol', 'Etanol'),
        ('flex', 'Flex (Gasolina/Etanol)'),
        ('diesel', 'Diesel'),
        ('eletrico', 'Elétrico'),
        ('hibrido', 'Híbrido'),
    ]
    
    marca = models.CharField(max_length=100, verbose_name='Marca')
    modelo = models.CharField(max_length=100, verbose_name='Modelo')
    ano = models.IntegerField(verbose_name='Ano')
    cor = models.CharField(max_length=50, verbose_name='Cor')
    placa = models.CharField(max_length=7, unique=True, verbose_name='Placa')
    chassi = models.CharField(max_length=17, unique=True, verbose_name='Chassi')
    tipo_combustivel = models.CharField(
        max_length=20,
        choices=TIPO_COMBUSTIVEL,
        verbose_name='Tipo de Combustível'
    )
    valor = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name='Valor (R$)'
    )
    data_cadastro = models.DateTimeField(auto_now_add=True, verbose_name='Data de Cadastro')
    data_atualizacao = models.DateTimeField(auto_now=True, verbose_name='Última Atualização')
    
    class Meta:
        verbose_name = 'Carro'
        verbose_name_plural = 'Carros'
        ordering = ['-data_cadastro']
    
    def __str__(self):
        return f"{self.marca} {self.modelo} - {self.placa}"

