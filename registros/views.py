from django.shortcuts import render, redirect
from .forms import ComentarioContactoForm
from .models import ComentarioContacto


def registrar(request):
    if request.method == 'POST':
        form = ComentarioContactoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('ConsultarComentario')
    form = ComentarioContactoForm()
    return render(request, 'registros/contacto.html', {'form': form})


def contacto(request):
    return render(request, "registros/contacto.html")


def consultarComentario(request):
    comentarios = ComentarioContacto.objects.all()
    return render(request, 'registros/consultarComentario.html', {'comentarios': comentarios})