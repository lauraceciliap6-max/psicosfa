"""
URL configuration for Psicosfa project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import include, path
from Modulos.Academico.views import test,agregar_ComentariosDoscentes,agregar_ComentariosAlumno,id_estudiante,id_estudiantediagnostico,modificar_historial,id_estudiantehistorial,modificar_diagnostico,eliminar_diagnostico,Listadosestudianteshistorial,Listadosregistro, modificar_acudientes, eliminar_acudientes,Listadosestudiantesregistro,Listadosacudientes
from Modulos.Academico.views import modificar_registro,Listadoscomentariodoscentes,eliminar_registro,eliminar_historial,  agregar_psicologa, agregar_estudiante, agregar_acudiente, agregar_historialfamiliar,agregar_registrocita, modificar_academico, Listadosestudiantes, eliminar_academico, agregar_diagnosticoeps, agregar_trastorno, agregar_convivencias, agregar_informaciondocentes, test, calendario
from Modulos.Academico.views import modificar_convivencia, eliminar_convivencia, Listadosconvivencias
from Modulos.Academico.views import modificar_infodocentes,Listadospsicologo,modificar_admin,eliminar_admin,actualizar_nombre,Listadoscomentariolumnos, eliminar_infodocentes, Listadosinfodocentes
from Modulos.Academico.views import inicioSuperAdministrador,estudiante_pdf,Listadosblog,agregar_blogalumno,inicioadmin,iniciodoscente, inicio

from Modulos.Academico import views
from Modulos.Academico.views import *
from django.contrib.auth import views as auth_views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('login/', user_login, name="login"),
    path('test/', test, name="index"),
    path('inicioSuperAdministrador/', iniciosuperadmin, name="inicioSuperAdministrador"),
    path('inicioadmin/', inicioadmin, name="inicioadmin"),
    path('iniciodoscente/', iniciodoscentes, name="iniciodoscente"),
    path('inicio/', inicioestudiantes, name="inicio"),

    path('index/', index, name="index1"),
    path('health/', health, name="health"),
    path('contact/', contact, name="contact"),
    path('client/', client, name="client"),
    path('medicine/', medicine, name="medicine"),
    path('news/', news, name="news"),

    path('calendario/', calendario, name="calendario"),
    path('mostrar-calendario/', views.mostrar_calendario, name='mostrar_calendario'),

    path('agregar_psicologa/', agregar_psicologa),
    path('agregar_estudiante/', agregar_estudiante, name="agregar_estudiante"),
    path('agregar_acudiente/', agregar_acudiente),
    path('agregar_registrocita/', agregar_registrocita),
    path('agregar_historialfamiliar/', agregar_historialfamiliar),
    path('agregar_diagnosticoeps/', agregar_diagnosticoeps),
    path('agregar_trastorno/', agregar_trastorno),
    path('agregar_convivencia/', agregar_convivencias),
    path('agregar_informacionparadocentes/', agregar_informaciondocentes),
    path('agregar_comentario/', agregar_ComentariosDoscentes),
    path('agregar_comentarioalumno/', agregar_ComentariosAlumno),
    path('agregar_blogalumno/', agregar_blogalumno),
    path('pdf/<int:codigo>/', estudiante_pdf, name='pdf'),

    path('Listadospsicologo/', Listadospsicologo, name='Listadospsicologo'),
    path('modificar-admin/<int:codigo>/', modificar_admin, name="modificar-admin"),
    path('eliminar-admin/<int:codigo>/', eliminar_admin, name="eliminar-admin"),


    path('eliminar-estudiante/', eliminar_academico, name="eliminar_academico"),
    path('estudiantes/', Listadosestudiantes, name='Listadosestudiantes'),
    path('modificar-academico/<int:codigo>/', modificar_academico, name="modificar_academico"),
    path('eliminar-academico/<int:codigo>/', eliminar_academico, name="eliminar_academico"),
    

    path('acudientes/', Listadosacudientes, name='Listadosacudientes'),
    path('modificar-acudiente/<int:codigo>/', modificar_acudientes, name="modificar_acudientes"),
    path('eliminar-acudiente/<int:codigo>/', eliminar_acudientes, name="eliminar_acudientes"),


    path('estudiantesregistro/', Listadosestudiantesregistro, name='Listadosregistro'),
    path('registrosdecitas/<int:codigo>/', id_estudiante, name='registros'),
    path('modificar-registro/<int:codigo>/', modificar_registro, name="modificar_registro"),
    path('eliminar-registro/<int:codigo>/', eliminar_registro, name="eliminar_registro"),


    path('estudianteshistorial/', Listadosestudianteshistorial, name='Listadoshistorial'),

    path('diagnostico/<int:codigo>/', id_estudiantediagnostico, name='diagnostico'),
    path('modificar-diagnostico/<int:codigo>/', modificar_diagnostico, name="modificar_diagnostico"),
    path('eliminar-diagnostico/<int:codigo>/', eliminar_diagnostico, name="eliminar_diagnostico"),

    path('historial/<int:codigo>/', id_estudiantehistorial, name='historial'),
    path('modificar-historial/<int:codigo>/', modificar_historial, name="modificar_historial"),
    path('eliminar-historial/<int:codigo>/', eliminar_historial, name="eliminar_historial"),

    path('convivencia/', Listadosconvivencias, name='convivencia'),
    path('modificar-convivencia/<int:codigo>/', modificar_convivencia, name="modificar_convivencia"),
    path('eliminar-convivencia/<int:codigo>/', eliminar_convivencia, name="eliminar_convivencia"),


    path('infodocentes/', Listadosinfodocentes, name='infodocentes'),
    path('modificar-infodocentes/<int:codigo>/', modificar_infodocentes, name="modificar_infodocentes"),
    path('eliminar-infodocentes/<int:codigo>/', eliminar_infodocentes, name="eliminar_infodocentes"),
    

    path('comentarioA/', Listadoscomentariolumnos, name='comentarioA'),
    path('comentarioD/', Listadoscomentariodoscentes, name='comentarioD'),
    path('actualizarnombre/', actualizar_nombre, name='actualizarnombre'),


    path('blog/', Listadosblog, name='blog'),
    path('modificar-blog/<int:codigo>/', modificar_blog, name="modificar_blog"),
    path('eliminar-blog/<int:codigo>/', eliminar_blog, name="eliminar_blog"),
    

    ]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)