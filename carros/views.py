from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Carro
from .forms import CarroForm


def lista_carros(request):
    """Lista todos os carros cadastrados"""
    carros = Carro.objects.all()
    return render(request, 'carros/lista_carros.html', {'carros': carros})


def detalhe_carro(request, pk):
    """Exibe os detalhes de um carro específico"""
    carro = get_object_or_404(Carro, pk=pk)
    return render(request, 'carros/detalhe_carro.html', {'carro': carro})


def criar_carro(request):
    """Cria um novo carro"""
    if request.method == 'POST':
        form = CarroForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Carro cadastrado com sucesso!')
            return redirect('lista_carros')
    else:
        form = CarroForm()
    return render(request, 'carros/form_carro.html', {'form': form, 'titulo': 'Cadastrar Carro'})


def editar_carro(request, pk):
    """Edita um carro existente"""
    carro = get_object_or_404(Carro, pk=pk)
    if request.method == 'POST':
        form = CarroForm(request.POST, instance=carro)
        if form.is_valid():
            form.save()
            messages.success(request, 'Carro atualizado com sucesso!')
            return redirect('detalhe_carro', pk=carro.pk)
    else:
        form = CarroForm(instance=carro)
    return render(request, 'carros/form_carro.html', {'form': form, 'carro': carro, 'titulo': 'Editar Carro'})


def deletar_carro(request, pk):
    """Deleta um carro"""
    carro = get_object_or_404(Carro, pk=pk)
    if request.method == 'POST':
        carro.delete()
        messages.success(request, 'Carro deletado com sucesso!')
        return redirect('lista_carros')
    return render(request, 'carros/confirmar_deletar.html', {'carro': carro})

