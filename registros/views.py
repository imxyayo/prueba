from django.shortcuts import render, redirect, get_object_or_404
from .forms import ComentarioContactoForm
from .models import ComentarioContacto, Alumnos
import datetime
from .models import Archivo
from .forms import FormArchivos
from django.contrib import messages
from django.shortcuts import render

def archivos(request):
    if request.method == 'POST':
        form = FormArchivos(request.POST, request.FILES)
        if form.is_valid():
            titulo = request.POST['titulo']
            descripcion = request.POST['descripcion']
            archivo = request.FILES['archivo']
            insert = Archivo(titulo=titulo, descripcion=descripcion, archivo=archivo)
            insert.save()
            return render(request, "registros/archivos.html")
        else:
            messages.error(request, "Error al procesar el formulario")
    else:
        return render(request, "registros/archivos.html", {'archivo': Archivo.objects.all()})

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


def eliminarComentarioContacto(request, id, confirmacion='registros/confirmarEliminacion.html'):
    comentario = get_object_or_404(ComentarioContacto, id=id)
    if request.method == 'POST':
        comentario.delete()
        return redirect('ConsultarComentario')
    return render(request, confirmacion, {'object': comentario})


def editarComentarioContacto(request, id):
    comentario = get_object_or_404(ComentarioContacto, id=id)
    if request.method == 'POST':
        form = ComentarioContactoForm(request.POST, instance=comentario)
        if form.is_valid():
            form.save()
            return redirect('ConsultarComentario')
    return render(request, 'registros/editarComentario.html', {'comentario': comentario})


def consultas(request):
    return render(request, 'registros/consultas.html')


def consultar1(request):
    alumnos = Alumnos.objects.filter(carrera="TI")
    return render(request, "registros/consultas.html", {'alumnos': alumnos})


def consultar2(request):
    alumnos = Alumnos.objects.filter(carrera__iexact="TI").filter(turno__iexact="Matutino")
    return render(request, "registros/consultas.html", {'alumnos': alumnos})


def consultar3(request):
    alumnos = Alumnos.objects.all().only("matricula", "nombre", "carrera", "turno", "imagen")
    return render(request, "registros/consultas.html", {'alumnos': alumnos})


def consultar4(request):
    alumnos = Alumnos.objects.filter(nombre__icontains="JU")
    return render(request, "registros/consultas.html", {'alumnos': alumnos})


def consultar5(request):
    alumnos = Alumnos.objects.filter(turno__iexact="Vespertino")
    return render(request, "registros/consultas.html", {'alumnos': alumnos})


# ========== CONSULTAS ORM SOBRE COMENTARIOCONTACTO ==========

# Consulta 1: Comentarios entre fechas (1 a 31 de agosto de 2026)
def comentarios_por_rango_fechas(request):
    fecha_inicio = datetime.date(2026, 8, 1)
    fecha_fin = datetime.date(2026, 8, 31)
    comentarios = ComentarioContacto.objects.filter(
        created__range=(fecha_inicio, fecha_fin)
    )
    return render(request, 'registros/consultarComentario.html', {'comentarios': comentarios})


# Consulta 2: Buscar expresión "hola" en el mensaje
def comentarios_por_expresion(request):
    comentarios = ComentarioContacto.objects.filter(
        mensaje__icontains="hola"
    )
    return render(request, 'registros/consultarComentario.html', {'comentarios': comentarios})


# Consulta 3: Comentarios por usuario "charliecrack"
def comentarios_por_usuario(request):
    comentarios = ComentarioContacto.objects.filter(
        usuario__iexact="charliecrack"
    )
    return render(request, 'registros/consultarComentario.html', {'comentarios': comentarios})


# Consulta 4: Comentarios ordenados por fecha descendente
def comentarios_ordenados_fecha(request):
    comentarios = ComentarioContacto.objects.all().order_by('-created')
    return render(request, 'registros/consultarComentario.html', {'comentarios': comentarios})


# Consulta 5: Comentarios que excluyan usuario "ssss"
def comentarios_excluyentes(request):
    comentarios = ComentarioContacto.objects.exclude(
        usuario__iexact="ssss"
    )
    return render(request, 'registros/consultarComentario.html', {'comentarios': comentarios})


# ========== CONSULTAS SQL SOBRE COMENTARIOCONTACTO ==========

# SQL Consulta 1: Comentarios entre fechas (1 a 31 agosto de 2026)
def comentarios_sql_rango_fechas(request):
    comentarios = ComentarioContacto.objects.raw('''
        SELECT id, usuario, mensaje, created 
        FROM registros_comentariocontacto 
        WHERE created BETWEEN "2026-08-01" AND "2026-08-31"
        ORDER BY created DESC
    ''')
    return render(request, 'registros/consultarComentario.html', {'comentarios': comentarios})


# SQL Consulta 2: Buscar expresión "hola"
def comentarios_sql_expresion(request):
    comentarios = ComentarioContacto.objects.raw('''
        SELECT id, usuario, mensaje, created 
        FROM registros_comentariocontacto 
        WHERE mensaje LIKE "%hola%"
        ORDER BY created DESC
    ''')
    return render(request, 'registros/consultarComentario.html', {'comentarios': comentarios})


# SQL Consulta 3: Comentarios del usuario "charliecrack"
def comentarios_sql_usuario(request):
    comentarios = ComentarioContacto.objects.raw('''
        SELECT id, usuario, mensaje, created 
        FROM registros_comentariocontacto 
        WHERE usuario = "charliecrack"
        ORDER BY created DESC
    ''')
    return render(request, 'registros/consultarComentario.html', {'comentarios': comentarios})


# SQL Consulta 4: Todos ordenados por fecha DESC
def comentarios_sql_ordenados(request):
    comentarios = ComentarioContacto.objects.raw('''
        SELECT id, usuario, mensaje, created 
        FROM registros_comentariocontacto 
        ORDER BY created DESC
    ''')
    return render(request, 'registros/consultarComentario.html', {'comentarios': comentarios})

# SQL Consulta 5: Excluyendo usuario "ssss"
def comentarios_sql_excluyentes(request):
    comentarios = ComentarioContacto.objects.raw('''
        SELECT id, usuario, mensaje, created 
        FROM registros_comentariocontacto 
        WHERE usuario != "ssss"
        ORDER BY created DESC
    ''')
    return render(request, 'registros/consultarComentario.html', {'comentarios': comentarios})