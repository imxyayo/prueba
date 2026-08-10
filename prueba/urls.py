"""
URL configuration for prueba project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpattern  s:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from inicio.views import principal
from inicio.views import contacto
from inicio.views import formulario
from inicio.views import nombre
from inicio.views import ejemplo
from django.conf import settings
from registros import views as views_registros


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', principal, name='principal'),
    path('nombre/', nombre, name='nombre'),
    path('contacto/', views_registros.contacto, name='contacto'),
    path('formulario/', formulario, name='formulario'),
    path('ejemplo/', ejemplo, name='ejemplo'),
    path('registrar/', views_registros.registrar, name="Registrar"),
    path('consultarComentario/', views_registros.consultarComentario, name="ConsultarComentario"),
    path('eliminarComentario/<int:id>/', views_registros.eliminarComentarioContacto, name='EliminarComentarioContacto'),
    path('editarComentario/<int:id>/', views_registros.editarComentarioContacto, name='EditarComentarioContacto'),
    path('consultas/', views_registros.consultas, name='Consultas'),
    path('consultas1/', views_registros.consultar1, name="Consultas1"),
    path('consultas2/', views_registros.consultar2, name="Consultas2"),
    path('consultas3/', views_registros.consultar3, name="Consultas3"),
    path('consultas4/', views_registros.consultar4, name="Consultas4"),
    path('consultas5/', views_registros.consultar5, name="Consultas5"),

    
    # Consultas ORM sobre ComentarioContacto
    path('comentarios_rango/', views_registros.comentarios_por_rango_fechas, name='ComentariosRango'),
    path('comentarios_expresion/', views_registros.comentarios_por_expresion, name='ComentariosExpresion'),
    path('comentarios_usuario/', views_registros.comentarios_por_usuario, name='ComentariosUsuario'),
    path('comentarios_fecha/', views_registros.comentarios_ordenados_fecha, name='ComentariosFecha'),
    path('comentarios_excluyentes/', views_registros.comentarios_excluyentes, name='ComentariosExcluyentes'),
    
    # Consultas SQL sobre ComentarioContacto
    path('comentarios_sql_rango/', views_registros.comentarios_sql_rango_fechas, name='ComentariosSQLRango'),
    path('comentarios_sql_expresion/', views_registros.comentarios_sql_expresion, name='ComentariosSQLExpresion'),
    path('comentarios_sql_usuario/', views_registros.comentarios_sql_usuario, name='ComentariosSQLUsuario'),
    path('comentarios_sql_fecha/', views_registros.comentarios_sql_ordenados, name='ComentariosSQLFecha'),
    path('comentarios_sql_excluyentes/', views_registros.comentarios_sql_excluyentes, name='ComentariosSQLExcluyentes'),

    path('subir/', views_registros.archivos, name='subir'),
]

if settings.DEBUG:
    from django.conf.urls.static import static
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )