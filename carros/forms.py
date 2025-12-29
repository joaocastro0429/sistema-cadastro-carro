from django import forms
from .models import Carro


class CarroForm(forms.ModelForm):
    """Formulário para cadastro e edição de carros"""
    
    class Meta:
        model = Carro
        fields = ['marca', 'modelo', 'ano', 'cor', 'placa', 'chassi', 'tipo_combustivel', 'valor']
        widgets = {
            'marca': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ex: Toyota'}),
            'modelo': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ex: Corolla'}),
            'ano': forms.NumberInput(attrs={'class': 'form-control', 'min': '1900', 'max': '2100'}),
            'cor': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ex: Branco'}),
            'placa': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'ABC1234', 'maxlength': '7'}),
            'chassi': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '17 caracteres', 'maxlength': '17'}),
            'tipo_combustivel': forms.Select(attrs={'class': 'form-control'}),
            'valor': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': '0', 'placeholder': '0.00'}),
        }
        labels = {
            'marca': 'Marca',
            'modelo': 'Modelo',
            'ano': 'Ano',
            'cor': 'Cor',
            'placa': 'Placa',
            'chassi': 'Chassi',
            'tipo_combustivel': 'Tipo de Combustível',
            'valor': 'Valor (R$)',
        }

