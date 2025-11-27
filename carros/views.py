from django.shortcuts import render, redirect
from .forms import CarroForm
from .models import Carro

def cadastro_listagem(request):
    if request.method == 'POST':
        form = CarroForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('cadastro_listagem')
    else:
        form = CarroForm()

    carros = Carro.objects.all().order_by('-id')
    return render(request, 'carros/cadastro_listagem.html', {
        'form': form,
        'carros': carros,
    })

