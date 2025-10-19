from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .forms import *
from django.contrib import messages
from django.shortcuts import redirect
from django.template.loader import get_template
from django.http import HttpResponse
from .models import *
from django.http import JsonResponse

#Pdf
from .utils import render_to_pdf
from io import BytesIO
from django.template import context
from django.template.loader import get_template
from xhtml2pdf import pisa

#--------- landing}

def index(request):
	return render(request, 'html/index.html')

def health(request):
	return render(request, 'html/health.html')

def contact(request):
	return render(request, 'html/contact.html')

def client(request):
	return render(request, 'html/client.html')

def medicine(request):
	return render(request, 'html/medicine.html')

def news(request):
	return render(request, 'html/news.html')

def estudiante_pdf(request, codigo):
    try:
    # Filter RegistrosCita objects by student ID
        est = get_object_or_404(Estudiantes, IdentificacionEstudiante=codigo)
        estudiante = RegistrosCita.objects.filter(estudianteid=codigo)  # Use get() for single object
    except RegistrosCita.DoesNotExist:
        return HttpResponse('Estudiante no encontrado')  # Handle student not found case
    template_path="pdf_estudiante.html"
    context ={'estudiante':estudiante,
			  'est':est,
        'comp':{'name':'COSFA', 'rut':'8003488-5', 'address':'Calle 52 #14-44'}
        }
    response=HttpResponse(content_type='application/pdf')
    response['Content-Disposition']='attachment; filename="lista_de_registros.pdf"'
    template=get_template('pdf_estudiante.html')
    html=template.render(context)
    pisa_status=pisa.CreatePDF(
        html, dest=response)
    if pisa_status.err:
        return HttpResponse('Se presentaron algunos problemas <pre>' + html + '</pre>')
    return response
#---------------------------------------------------------------------------------------------
#Procesador de contextos
def base_template_selector(request):
	rol_usuario = request.session.get('rol')
	base_template = 'index.html'

	if rol_usuario == 'Administrador':
		base_template = 'index.html'
	elif rol_usuario == 'Profesor':
		base_template = 'index_doscentes.html'
	elif rol_usuario == 'Estudiante':
		base_template = 'index_estudiantes.html'
	elif rol_usuario == 'SuperAdministrador':
		base_template = 'index_superadmin.html'

	return {'base_template': base_template}

def inicioadmin(request):
	rol_Administrador = request.session['rol']

	if rol_Administrador == "Administrador":
		return render(request, "inicioadmin.html", {})
	else:

		messages.error(request, "Acceso no permitido.")
		return redirect('login')

def iniciodoscentes(request):
	rol_Doscentes = request.session['rol']

	if rol_Doscentes == "Profesor":
		return render(request, "iniciodoscentes.html", {})
	else:

		messages.error(request, "Acceso no permitido.")
		return redirect('login')

def inicioestudiantes(request):

	rol_usuario = request.session['rol']

	if rol_usuario == "Estudiante":
		return render(request, "inicioestudiante.html", {})
	else:

		messages.error(request, "Acceso no permitido.")
		return redirect('login')
	
def iniciosuperadmin(request):
	rol_superadmin = request.session['rol']

	if rol_superadmin == "SuperAdministrador":
		return render(request, "inicioSuperAdministrador.html", {})
	else:

		messages.error(request, "Acceso no permitido.")
		return redirect('login')
#---------------------------------------------------------------------------------------------
#login

def user_login(request):
	if request.method == 'POST':
		nombre_usu = request.POST['nombre_usu']
		contrasena = request.POST['contrasena']

		try:
			estudiante = Estudiantes.objects.get(nombre_usu=nombre_usu)
			if estudiante.contrasena == contrasena:
				# Iniciar sesión del estudiante
				request.session['identificacion'] = estudiante.IdentificacionEstudiante
				request.session['nombre'] = estudiante.NombreEstudiante
				request.session['rol'] = estudiante.rol
				# ...
				return redirect('inicio')
		except Estudiantes.DoesNotExist:
			pass  # Manejar la excepción de estudiante no encontrado

		try:
			profesor = Profesor.objects.get(nombre_usu=nombre_usu)
			if profesor.contrasena == contrasena:
				# Iniciar sesión del docente
				request.session['identificacion'] = profesor.cedula_profesor
				request.session['nombre'] = profesor.nombre_profesor
				request.session['rol'] = profesor.rol
				# ...
				return redirect('iniciodoscente')
		except Profesor.DoesNotExist:
			pass  # Manejar la excepción de docente no encontrado

		try:
			admin = Admin.objects.get(nombre_usu=nombre_usu)
			if admin.contrasena == contrasena:
				# Iniciar sesión del personal administrativo
				request.session['identificacion'] = admin.cedula_admin
				request.session['nombre'] = admin.nombre_admin
				request.session['rol'] = admin.rol
				# ...
				return redirect('inicioadmin')
		except Admin.DoesNotExist:
			pass  # Manejar la excepción de personal administrativo no encontrado

		try:
			Superadmin = superadmin.objects.get(nombre_usu=nombre_usu)
			if Superadmin.contrasena == contrasena:
				# Iniciar sesión del personal administrativo
				request.session['identificacion'] = Superadmin.cedula_superadmin
				request.session['nombre'] = Superadmin.nombre_superadmin
				request.session['rol'] = Superadmin.rol
				# ...
				return redirect('inicioSuperAdministrador')
		except superadmin.DoesNotExist:
			pass  # Manejar la excepción de personal administrativo no encontrado

		# Si no se encuentra el usuario en ninguna tabla, mostrar mensaje de error
		messages.error(request, 'Usuario no encontrado.')

	return render(request, 'login.html')



#---------------------------------------------------------------------------------------------
#Funciones extra

def agregar_trastorno(request):
	data={
		'form': trastornoForm()
	}

	if request.method =='POST':
		formulario = trastornoForm(data=request.POST, files=request.FILES)
		if formulario.is_valid():
			formulario.save()
			data["mensaje"]="guardado correctamente"
		else:
			data["form"]=formulario
			data["mensaje"]="el archivo ya existe"
	return render(request, 'agregar_trastorno.html', data)
#---------------------------------------------------------------------------------------------


#----------------------------------------------------------------------------------------------
#Funciones de mostrar calendario para Laura la psicologa

def mostrar_calendario(request):
	return render(request, 'test.html')


def test(request):
	return render(request, "test.html", {})



def inicioSuperAdministrador(request):
	return render(request, "inicioSuperAdministrador.html", {})
def inicioadmin(request):
	return render(request, "inicioadmin.html", {})
def iniciodoscente(request):
	return render(request, "iniciodoscentes.html", {})
def inicio(request):
	return render(request, "inicioestudiante.html", {})


def calendario(request):
	return render(request, "calendario.html", {})
#----------------------------------------------------------------------------------------------


#----------------------------------------------------------------------------------------------
#Funciones de agregar en orden, las que maneja el administrador superior a laura 

def agregar_psicologa(request):
	data={
		'form': PsicologiaForm()
	}

	if request.method =='POST':
		formulario = PsicologiaForm(data=request.POST, files=request.FILES)
		if formulario.is_valid():
			formulario.save()
			data["mensaje"]="guardado correctamente"
		else:
			data["form"]=formulario
			data["mensaje"]="el archivo ya existe"
	data['form'].fields['cedula_admin'].label = 'Cedula'
	data['form'].fields['nombre_admin'].label = 'Nombre'
	data['form'].fields['nombre_usu'].label = 'Usuario'
	data['form'].fields['contrasena'].label = 'Contraseña'
	data['form'].fields['FechadeNacimiento'].label = 'Fecha de Nacimiento'
	data['form'].fields['DireccionPsicologa'].label = 'Direccion'
	data['form'].fields['ContactoPsicologa'].label = 'Celular'
	data['form'].fields['NombreColegio'].label = 'Colegio'
	data['form'].fields['CorreoPsicologa'].label = 'Correo'
	data['form'].fields['NiveldeEducacion'].label = 'Nivel de Educacion'
	return render(request, 'agregar_psicologa.html', data)
#----------------------------------------------------------------------------------------------

#----------------------------------------------------------------------------------------------
#Funciones de agegar que maneja laura la psicologa en orden


def agregar_estudiante(request):
	data={
		'form': EstudianteForm()
	}

	if request.method =='POST':
		formulario = EstudianteForm(data=request.POST, files=request.FILES)
		if formulario.is_valid():
			formulario.save()
			data["mensaje"]="guardado correctamente"
		else:
			data["form"]=formulario
			data["mensaje"]="el archivo ya existe"

	data['form'].fields['IdentificacionEstudiante'].label = 'Número de identificación'
	data['form'].fields['NombreEstudiante'].label = 'Nombre'
	data['form'].fields['DireccionEstudiante'].label = 'Dirección'
	data['form'].fields['CelularEstudiante'].label = 'Teléfono'
	data['form'].fields['GradoEstudiante'].label = 'Grado'
	data['form'].fields['EdadEstudiante'].label = 'Edad'
	data['form'].fields['fechadenacimientoEstudiante'].label = 'Fecha de Nacimiento'
	data['form'].fields['gender'].label = 'Genero'
	data['form'].fields['CedulaPadre'].label = 'Cedula Padre'
	data['form'].fields['NombrePadre'].label = 'Nombre Padre'
	data['form'].fields['DireccionPadre'].label = 'Direccion Padre'
	data['form'].fields['CelularPadre'].label = 'Celular Padre'
	data['form'].fields['CorreoPadre'].label = 'Correo Padre'
	data['form'].fields['OcupacionPadre'].label = 'Ocupacion Padre'
	data['form'].fields['FechadenacimientoPadre'].label = 'Fecha de nacimiento Padre'
	data['form'].fields['genderpadre'].label = 'Genero Padre'
	data['form'].fields['CedulaMadre'].label = 'Cedula Madre'
	data['form'].fields['NombreMadre'].label = 'Nombre Madre'
	data['form'].fields['DireccionMadre'].label = 'Direccion Madre'
	data['form'].fields['CelularMadre'].label = 'Celular Madre'
	data['form'].fields['CorreoMadre'].label = 'Correo Madre'
	data['form'].fields['OcupacionMadre'].label = 'Ocupacion Madre'
	data['form'].fields['FechadenacimientoMadre'].label = 'Fecha de nacimiento Madre'
	data['form'].fields['gendermadre'].label = 'Genero Madre'
	data['form'].fields['nombre_usu'].label = 'Nombre Usuario'
	data['form'].fields['contrasena'].label = 'Contraseña'

	return render(request, 'agregarestudiante.html', data)


def agregar_acudiente(request):
	data={
		'form': AcudienteForm()
	}

	if request.method =='POST':
		formulario = AcudienteForm(data=request.POST, files=request.FILES)
		if formulario.is_valid():
			formulario.save()
			data["mensaje"]="guardado correctamente"
		else:
			data["form"]=formulario
			data["mensaje"]="el archivo ya existe"
			
	data['form'].fields['CedulaAcudiente'].label = 'Cedula'
	data['form'].fields['NombreAcudiente'].label = 'Nombre'
	data['form'].fields['DireccionAcudiente'].label = 'Dirección'
	data['form'].fields['CelularAcudiente'].label = 'Teléfono'
	data['form'].fields['CorreoAcudiente'].label = 'Correo'
	data['form'].fields['OcupacionAcudiente'].label = 'Ocupacion'
	data['form'].fields['FechadenacimientoAcudiente'].label = 'Fecha de Nacimiento'
	data['form'].fields['gender'].label = 'Genero'
	data['form'].fields['estudiante'].label = 'Estudiante ID'
	
	return render(request, 'agregaracudiente.html', data)


def agregar_registrocita(request):
	data={
		'form': RegistrocitaForm()
	}

	if request.method =='POST':
		formulario = RegistrocitaForm(data=request.POST, files=request.FILES)
		if formulario.is_valid():
			formulario.save()
			data["mensaje"]="guardado correctamente"
		else:
			data["form"]=formulario
			data["mensaje"]="el archivo ya existe"
						
	data['form'].fields['numeroregistrocita'].label = 'Numero Registro Cita'
	data['form'].fields['tematratado'].label = 'Tema Tratado'
	data['form'].fields['estudianteid'].label = 'Estudiante ID'
	data['form'].fields['resumen'].label = 'Resumen'
	data['form'].fields['valoracionfinal'].label = 'Valoracion Final'
	
	return render(request, 'agregar_registrocita.html', data)


def agregar_diagnosticoeps(request):
	data={
		'form': DiagnosticoEPSForm()
	}

	if request.method =='POST':
		formulario = DiagnosticoEPSForm(data=request.POST, files=request.FILES)
		if formulario.is_valid():
			formulario.save()
			data["mensaje"]="guardado correctamente"
		else:
			data["form"]=formulario
			data["mensaje"]="el archivo ya existe"
	data['form'].fields['idRegistroEPS'].label = 'ID Registro EPS'
	data['form'].fields['estudianteid'].label = 'Estudiante ID'
	data['form'].fields['Medicamentos'].label = 'Medicamentos(SI/NO)'
	data['form'].fields['Procesospsicologiaopsiquiatria'].label = 'Procesos Psicologia o Psiquiatria (SI/NO)'
	data['form'].fields['NombreMedicamento'].label = 'Nombre Medicamento'
	data['form'].fields['DosisMedicacion'].label = 'Dosis Medicacion'
	data['form'].fields['EnfermedadDiagnosticada'].label = 'Enfermedad Diagnosticada'
	data['form'].fields['Observaciones'].label = 'Observaciones'
	data['form'].fields['Concejos'].label = 'Consejos'
	return render(request, 'agregar_diagnosticoeps.html', data)


def agregar_historialfamiliar(request):
	data={
		'form': HistorialfamiliarForm()
	}

	if request.method =='POST':
		formulario = HistorialfamiliarForm(data=request.POST, files=request.FILES)
		if formulario.is_valid():
			formulario.save()
			data["mensaje"]="guardado correctamente"
		else:
			data["form"]=formulario
			data["mensaje"]="el archivo ya existe"  


	data['form'].fields['idhistorial'].label = 'ID Historial'
	data['form'].fields['estudianteid'].label = 'Estudiante ID'
	data['form'].fields['Acudientesid'].label = 'Acudientes ID'
	data['form'].fields['trastornopadre'].label = 'Trastorno Padre'
	data['form'].fields['trastornomadre'].label = 'Trastorno Madre'
	data['form'].fields['Especifiquesuseleccion'].label = 'Especifique Su Seleccion'
	data['form'].fields['Miembrosconlosquevive'].label = 'Miembros Con Los Que Vive'


	return render(request, 'agregar_historialfamiliar.html', data)

def agregar_convivencias(request):
	data={
		'form': convivenciasForm()
	}

	if request.method =='POST':
		formulario = convivenciasForm(data=request.POST, files=request.FILES)
		if formulario.is_valid():
			formulario.save()
			data["mensaje"]="guardado correctamente"
		else:
			data["form"]=formulario
			data["mensaje"]="el archivo ya existe"

	data['form'].fields['Codigo'].label = 'Codigo'
	data['form'].fields['Grados'].label = 'Grados'
	data['form'].fields['DocentesyAdministrativosPresentes'].label = 'Docentes y Administrativos Presentes'
	data['form'].fields['TemaaTratar'].label = 'Tema a Tratar'
	data['form'].fields['ActividadesRealizadas'].label = 'Actividades Realizadas'
	data['form'].fields['CostoTotalSalida'].label = 'Costo Total Salida'
	data['form'].fields['ResumendeConvivencias'].label = 'Resumen de Convivencias'
	data['form'].fields['ProblemasDestacados'].label = 'Problemas Destacados'
	data['form'].fields['ApuntesExtra'].label = 'Apuntes Extra'
	data['form'].fields['Inconvenientes'].label = 'Inconvenientes'

	return render(request, 'agregar_convivencias.html', data)


def agregar_informaciondocentes(request):
	data={
		'form': informaciondocentesForm()
	}

	if request.method =='POST':
		formulario = informaciondocentesForm(data=request.POST, files=request.FILES)
		if formulario.is_valid():
			formulario.save()
			data["mensaje"]="guardado correctamente"
		else:
			data["form"]=formulario
			data["mensaje"]="el archivo ya existe"

	data['form'].fields['idInformacion'].label = 'id Informacion'
	data['form'].fields['estudianteid'].label = 'Estudiante ID'
	data['form'].fields['Grado'].label = 'Grados'
	data['form'].fields['Enfermedades'].label = 'Enfermedades'
	data['form'].fields['ComportamientosHabituales'].label = 'Comportamientos Habituales'
	data['form'].fields['MedicacionyDosis'].label = 'Medicacion y Dosis'
	data['form'].fields['Recomendaciones'].label = 'Recomendaciones'
	
	return render(request, 'agregar_informaciondocentes.html', data)


def agregar_ComentariosDoscentes(request):
	data={
		'form': ComentariosDoscentesForm()
	}

	if request.method =='POST':
		formulario = ComentariosDoscentesForm(data=request.POST, files=request.FILES)
		if formulario.is_valid():
			doscente = request.session.get('nombre')
			formulario.instance.doscente = doscente
			formulario.save()
			data["mensaje"]="guardado correctamente"
		else:
			data["form"]=formulario
			data["mensaje"]="el archivo ya existe"
	data['form'].fields['idcomentario'].label = 'ID'
	data['form'].fields['estudianteid'].label = 'Estudiante ID'
	data['form'].fields['Espaciodelproblema'].label = 'Espacio del problema'
	data['form'].fields['Comentario'].label = 'Comentario'
	return render(request, 'agregar_comentariosdoscentes.html', data)


def agregar_ComentariosAlumno(request):
	data={
		'form': ComentariosAlumnoForm()
	}

	if request.method =='POST':
		formulario = ComentariosAlumnoForm(data=request.POST, files=request.FILES)
		if formulario.is_valid():
			estudiante = request.session.get('nombre')
			formulario.instance.estudiante = estudiante
			formulario.save()
			data["mensaje"]="guardado correctamente"
		else:
			data["form"]=formulario
			data["mensaje"]="el archivo ya existe"
	data['form'].fields['idcomentario'].label = 'ID'
	data['form'].fields['Espaciodelproblema'].label = 'Espacio del Problema'
	data['form'].fields['Comentario'].label = 'Comentario'
	return render(request, 'agregar_comentariosalumno.html', data)


def agregar_blogalumno(request):
	data={
		'form': BlogAlumnosForm()
	}

	if request.method =='POST':
		formulario = BlogAlumnosForm(data=request.POST, files=request.FILES)
		if formulario.is_valid():
			formulario.save()
			data["mensaje"]="guardado correctamente"
		else:
			data["form"]=formulario
			data["mensaje"]="el archivo ya existe"
			

	return render(request, 'agregarblogalumno.html', data)

#------------------------------------------------------------------------------------------------
def Listadosblog(request):
	Listadosblog=blogalumno.objects.all()
	return render(request, "listablog.html",{"blogalumno":Listadosblog})


def modificar_blog(request, codigo):
	blog=get_object_or_404(blogalumno, idalumnosblog=codigo)#busca un elemento

	data={
		'form':BlogAlumnosForm(instance=blog)
	}

	if request.method=='POST':
		formulario=BlogAlumnosForm(data=request.POST, instance=blog, files=request.FILES)
		if formulario.is_valid():
			formulario.save()
			messages.success(request, "Modificado Correctamente")
			data["mensaje"]="Archivo Modificado"
			return redirect(to='blog')
		else:
			#data["form"]=formulario
			data["mensaje"]="El archivo no existe"
			return redirect(to='blog')
		data["form"]=formulario
	
	return render(request, 'modificarblog.html', data)
	

def eliminar_blog(request, codigo):
	blog = get_object_or_404(blogalumno, idalumnosblog=codigo)
	blog.delete()
	messages.success(request, "Eliminado Correctamente")
	return redirect(to="blog")

#----------------------------------------------------------------------------------------------
#listados mostrar, eliminar y editar psicologa

def Listadospsicologo(request):
	Listadospsicologo=Admin.objects.all()
	return render(request, "listapsicologa.html",{"Admin":Listadospsicologo})


def modificar_admin(request, codigo):
	admin=get_object_or_404(Admin, cedula_admin=codigo)#busca un elemento

	data={
		'form':PsicologiaForm(instance=admin)
	}

	if request.method=='POST':
		formulario=PsicologiaForm(data=request.POST, instance=admin, files=request.FILES)
		if formulario.is_valid():
			formulario.save()
			messages.success(request, "Modificado Correctamente")
			data["mensaje"]="Archivo Modificado"
			return redirect(to='Listadospsicologo')
		else:
			#data["form"]=formulario
			data["mensaje"]="El archivo no existe"
			return redirect(to='Listadospsicologo')
		data["form"]=formulario
	data['form'].fields['cedula_admin'].label = 'Cedula'
	data['form'].fields['nombre_admin'].label = 'Nombre'
	data['form'].fields['nombre_usu'].label = 'Usuario'
	data['form'].fields['contrasena'].label = 'Contraseña'
	data['form'].fields['FechadeNacimiento'].label = 'Fecha de Nacimiento'
	data['form'].fields['DireccionPsicologa'].label = 'Direccion'
	data['form'].fields['ContactoPsicologa'].label = 'Celular'
	data['form'].fields['NombreColegio'].label = 'Colegio'
	data['form'].fields['CorreoPsicologa'].label = 'Correo'
	data['form'].fields['NiveldeEducacion'].label = 'Nivel de Educacion'
	return render(request, 'modificar_admin.html', data)
	

def eliminar_admin(request, codigo):
	admin = get_object_or_404(Admin, cedula_admin=codigo)
	admin.delete()
	messages.success(request, "Eliminado Correctamente")
	return redirect(to="Listadospsicologo")
#--------------------------------------------------------------------------------------------

#----------------------------------------------------------------------------------------------
#Listados estudiantes y funciones de eliminar y modificar

def Listadosestudiantes(request):
	listadosestudiantes=Estudiantes.objects.all()
	return render(request, "listaestudiante.html",{"Estudiantes":listadosestudiantes})


def eliminar_academico(request, codigo):
	estudiante = Estudiantes.objects.get(pk=codigo)
	estudiante.delete()
	return redirect('listadosestudiante')


def modificar_academico(request, codigo):
	estudiantes=get_object_or_404(Estudiantes, IdentificacionEstudiante=codigo)#busca un elemento

	data={
		'form':EstudianteForm(instance=estudiantes)
	}

	if request.method=='POST':
		formulario=EstudianteForm(data=request.POST, instance=estudiantes, files=request.FILES)
		if formulario.is_valid():
			formulario.save()
			messages.success(request, "Modificado Correctamente")
			data["mensaje"]="Archivo Modificado"
			return redirect(to='Listadosestudiantes')
		else:
			#data["form"]=formulario
			data["mensaje"]="El archivo no existe"
			return redirect(to='Listadosestudiantes')
		data["form"]=formulario
	data['form'].fields['IdentificacionEstudiante'].label = 'Número de identificación'
	data['form'].fields['NombreEstudiante'].label = 'Nombre'
	data['form'].fields['DireccionEstudiante'].label = 'Dirección'
	data['form'].fields['CelularEstudiante'].label = 'Teléfono'
	data['form'].fields['GradoEstudiante'].label = 'Grado'
	data['form'].fields['EdadEstudiante'].label = 'Edad'
	data['form'].fields['fechadenacimientoEstudiante'].label = 'Fecha de Nacimiento'
	data['form'].fields['gender'].label = 'Genero'
	data['form'].fields['CedulaPadre'].label = 'Cedula Padre'
	data['form'].fields['NombrePadre'].label = 'Nombre Padre'
	data['form'].fields['DireccionPadre'].label = 'Direccion Padre'
	data['form'].fields['CelularPadre'].label = 'Celular Padre'
	data['form'].fields['CorreoPadre'].label = 'Correo Padre'
	data['form'].fields['OcupacionPadre'].label = 'Ocupacion Padre'
	data['form'].fields['FechadenacimientoPadre'].label = 'Fecha de nacimiento Padre'
	data['form'].fields['genderpadre'].label = 'Genero Padre'
	data['form'].fields['CedulaMadre'].label = 'Cedula Madre'
	data['form'].fields['NombreMadre'].label = 'Nombre Madre'
	data['form'].fields['DireccionMadre'].label = 'Direccion Madre'
	data['form'].fields['CelularMadre'].label = 'Celular Madre'
	data['form'].fields['CorreoMadre'].label = 'Correo Madre'
	data['form'].fields['OcupacionMadre'].label = 'Ocupacion Madre'
	data['form'].fields['FechadenacimientoMadre'].label = 'Fecha de nacimiento Madre'
	data['form'].fields['gendermadre'].label = 'Genero Madre'
	data['form'].fields['nombre_usu'].label = 'Nombre Usuario'
	data['form'].fields['contrasena'].label = 'Contraseña'
	return render(request, 'modificarestudiante.html', data)
	

def eliminar_academico(request, codigo):
	estudiantes = get_object_or_404(Estudiantes, IdentificacionEstudiante=codigo)
	estudiantes.delete()
	messages.success(request, "Eliminado Correctamente")
	return redirect(to="Listadosestudiantes")
#----------------------------------------------------------------------------------------------


#----------------------------------------------------------------------------------------------
#Listados acudiantes y funciones de modificar y eliminar

def Listadosacudientes(request):
	Listadosacudientes=Acudientes.objects.all()
	return render(request, "listadoacudientes.html",{"Acudientes":Listadosacudientes})


def modificar_acudientes(request, codigo):
	acudientes=get_object_or_404(Acudientes, CedulaAcudiente=codigo)#busca un elemento

	data={
		'form':AcudienteForm(instance=acudientes)
	}

	if request.method=='POST':
		formulario=AcudienteForm(data=request.POST, instance=acudientes, files=request.FILES)
		if formulario.is_valid():
			formulario.save()
			messages.success(request, "Modificado Correctamente")
			data["mensaje"]="Archivo Modificado"
			return redirect(to='Listadosacudientes')
		else:
			#data["form"]=formulario
			data["mensaje"]="El archivo no existe"
			return redirect(to='Listadosacudientes')
		data["form"]=formulario

	data['form'].fields['CedulaAcudiente'].label = 'Cedula'
	data['form'].fields['NombreAcudiente'].label = 'Nombre'
	data['form'].fields['DireccionAcudiente'].label = 'Dirección'
	data['form'].fields['CelularAcudiente'].label = 'Teléfono'
	data['form'].fields['CorreoAcudiente'].label = 'Correo'
	data['form'].fields['OcupacionAcudiente'].label = 'Ocupacion'
	data['form'].fields['FechadenacimientoAcudiente'].label = 'Fecha de Nacimiento'
	data['form'].fields['gender'].label = 'Genero'
	data['form'].fields['estudiante'].label = 'Estudiante ID'
	return render(request, 'modificaracudiente.html', data)
	

def eliminar_acudientes(request, codigo):
	acudientes = get_object_or_404(Acudientes, CedulaAcudiente=codigo)
	acudientes.delete()
	messages.success(request, "Eliminado Correctamente")
	return redirect(to="Listadosacudientes")
#------------------------------------------------------------------------------------------------


#-----------------------------------------------------------------------------------------------
#registro de citas mostrar, eliminar y editar orden

def Listadosestudiantesregistro(request):
	listadosestudiantesregistro=Estudiantes.objects.all()
	return render(request, "listaregistrocita.html",{"Estudiantes":listadosestudiantesregistro})


def id_estudiante(request, codigo):

	estudiantes = get_object_or_404(Estudiantes, IdentificacionEstudiante=codigo)
	registros_cita = RegistrosCita.objects.filter(estudianteid=estudiantes)
	context = {
		'estudiantes': estudiantes,
		'registros_cita': registros_cita
	}
	return render(request, 'registrosdecitas.html', context)


def Listadosregistro(request):
	listadosregistro=RegistrosCita.objects.all()
	return render(request, "registrosdecitas.html",{"RegistrosCita":listadosregistro})


def modificar_registro(request, codigo):
	registro = get_object_or_404(RegistrosCita, numeroregistrocita=codigo)
	data = {
	'form': RegistrocitaForm(instance=registro)
	}
	if request.method == 'POST':
		formulario = RegistrocitaForm(data=request.POST, instance=registro, files=request.FILES)
		if formulario.is_valid():
			formulario.save()
			messages.success(request, "Modificado Correctamente")
			data["mensaje"] = "Registro Modificado"
			return redirect(to='registros', codigo=registro.estudianteid.IdentificacionEstudiante)
		else:
			#data["form"]=formulario
			data["mensaje"]="El archivo no existe"
			return redirect(to='registros')
		data["form"]=formulario

	data['form'].fields['numeroregistrocita'].label = 'Numero Registro Cita'
	data['form'].fields['tematratado'].label = 'Tema Tratado'
	data['form'].fields['estudianteid'].label = 'Estudiante ID'
	data['form'].fields['resumen'].label = 'Resumen'
	data['form'].fields['valoracionfinal'].label = 'Valoracion Final'
	return render(request, 'modificarregistro.html', data)


def eliminar_registro(request, codigo):
	registro = get_object_or_404(RegistrosCita, numeroregistrocita=codigo)
	registro.delete()
	messages.success(request, "Eliminado Correctamente")
	return redirect(to='registros', codigo=registro.estudianteid.IdentificacionEstudiante)
#-----------------------------------------------------------------------------------------------


#-----------------------------------------------------------------------------------------------
#Mostrar lista estudiantes para diagnostico e historial familiar

def Listadosestudianteshistorial(request):
	listadosestudianteshistorial=Estudiantes.objects.all()
	return render(request, "listahistorial.html",{"Estudiantes":listadosestudianteshistorial})
#-----------------------------------------------------------------------------------------------


#-----------------------------------------------------------------------------------------------
#Mostrar por id, modificar y eliminar diagnostico eps

def id_estudiantediagnostico(request, codigo):
	estudiantes = get_object_or_404(Estudiantes, IdentificacionEstudiante=codigo)
	diagnostico = DiagnosticoEPS.objects.filter(estudianteid=estudiantes)

	context = {
		'estudiantes': estudiantes,
		'diagnostico': diagnostico
	}
	return render(request, 'listadiagnostico.html', context)

def modificar_diagnostico(request, codigo):
	diagnostico=get_object_or_404(DiagnosticoEPS, idRegistroEPS=codigo)#busca un elemento

	data={
		'form':DiagnosticoEPSForm(instance=diagnostico)
	}

	if request.method=='POST':
		formulario=DiagnosticoEPSForm(data=request.POST, instance=diagnostico, files=request.FILES)
		if formulario.is_valid():
			formulario.save()
			messages.success(request, "Modificado Correctamente")
			data["mensaje"]="Archivo Modificado"
			return redirect(to='diagnostico', codigo=diagnostico.estudianteid.IdentificacionEstudiante)

		else:
			#data["form"]=formulario
			data["mensaje"]="El archivo no existe"
			return redirect(to='diagnostico')
		data["form"]=formulario
	data['form'].fields['idRegistroEPS'].label = 'ID Registro EPS'
	data['form'].fields['estudianteid'].label = 'Estudiante ID'
	data['form'].fields['Medicamentos'].label = 'Medicamentos(SI/NO)'
	data['form'].fields['Procesospsicologiaopsiquiatria'].label = 'Procesos Psicologia o Psiquiatria (SI/NO)'
	data['form'].fields['NombreMedicamento'].label = 'Nombre Medicamento'
	data['form'].fields['DosisMedicacion'].label = 'Dosis Medicacion'
	data['form'].fields['EnfermedadDiagnosticada'].label = 'Enfermedad Diagnosticada'
	data['form'].fields['Observaciones'].label = 'Observaciones'
	data['form'].fields['Concejos'].label = 'Consejos'
	return render(request, 'modificardiagnostico.html', data)
	

def eliminar_diagnostico(request, codigo):
	diagnostico = get_object_or_404(DiagnosticoEPS, idRegistroEPS=codigo)
	diagnostico.delete()
	messages.success(request, "Eliminado Correctamente")
	return redirect(to='diagnostico', codigo=diagnostico.estudianteid.IdentificacionEstudiante)

#---------------------------------------------------------------------------------------------


#---------------------------------------------------------------------------------------------
#Mostrar por id, modificar y eliminar historial familiar

def id_estudiantehistorial(request, codigo):
	estudiantes = get_object_or_404(Estudiantes, IdentificacionEstudiante=codigo)
	historial_familiar = HistorialFamiliar.objects.filter(estudianteid=estudiantes)

	context = {
		'estudiantes': estudiantes,
		'historial_familiar': historial_familiar
	}
	return render(request, 'listahistorialfamilia.html', context)


def modificar_historial(request, codigo):
	historial = get_object_or_404(HistorialFamiliar, idhistorial=codigo)

	data = {
	'form': HistorialfamiliarForm(instance=historial)
	}

	if request.method == 'POST':
		formulario = HistorialfamiliarForm(data=request.POST, instance=historial, files=request.FILES)
		if formulario.is_valid():
			formulario.save()
			messages.success(request, "Modificado Correctamente")
			data["mensaje"] = "historial Modificado"
			return redirect(to='historial', codigo=historial.estudianteid.IdentificacionEstudiante)

		else:
			#data["form"]=formulario
			data["mensaje"]="El archivo no existe"
			return redirect(to='historial')
		data["form"]=formulario
	data['form'].fields['idhistorial'].label = 'ID Historial'
	data['form'].fields['estudianteid'].label = 'Estudiante ID'
	data['form'].fields['Acudientesid'].label = 'Acudientes ID'
	data['form'].fields['trastornopadre'].label = 'Trastorno Padre'
	data['form'].fields['trastornomadre'].label = 'Trastorno Madre'
	data['form'].fields['Especifiquesuseleccion'].label = 'Especifique Su Seleccion'
	data['form'].fields['Miembrosconlosquevive'].label = 'Miembros Con Los Que Vive'
	return render(request, 'modificarhistorial.html', data)


def eliminar_historial(request, codigo):
	historial = get_object_or_404(HistorialFamiliar, idhistorial=codigo)
	historial.delete()
	messages.success(request, "Eliminado Correctamente")
	return redirect(to='historial', codigo=historial.estudianteid.IdentificacionEstudiante)

#----------------------------------------------------------------------------------------------


#----------------------------------------------------------------------------------------------
#Funciones de mostrar, modifiar y eliminar convivencias

def Listadosconvivencias(request):
	Listadosconvivencias=Convivencias.objects.all()
	return render(request, "listaconvivencia.html",{"Convivencias":Listadosconvivencias})


def modificar_convivencia(request, codigo):
	convivencia = get_object_or_404(Convivencias, Codigo=codigo)

	data = {
	'form': convivenciasForm(instance=convivencia)
	}

	if request.method == 'POST':
		formulario = convivenciasForm(data=request.POST, instance=convivencia, files=request.FILES)
		if formulario.is_valid():
			formulario.save()
			messages.success(request, "Modificado Correctamente")
			data["mensaje"] = "convivencia Modificado"
			return redirect(to='convivencia')
	
		else:
			#data["form"]=formulario
			data["mensaje"]="El archivo no existe"
			return redirect(to='convivencia')
		data["form"]=formulario
	data['form'].fields['Codigo'].label = 'Codigo'
	data['form'].fields['Grados'].label = 'Grados'
	data['form'].fields['DocentesyAdministrativosPresentes'].label = 'Docentes y Administrativos Presentes'
	data['form'].fields['TemaaTratar'].label = 'Tema a Tratar'
	data['form'].fields['ActividadesRealizadas'].label = 'Actividades Realizadas'
	data['form'].fields['CostoTotalSalida'].label = 'Costo Total Salida'
	data['form'].fields['ResumendeConvivencias'].label = 'Resumen de Convivencias'
	data['form'].fields['ProblemasDestacados'].label = 'Problemas Destacados'
	data['form'].fields['ApuntesExtra'].label = 'Apuntes Extra'
	data['form'].fields['Inconvenientes'].label = 'Inconvenientes'
	return render(request, 'modificarconvivencia.html', data)


def eliminar_convivencia(request, codigo):
	convivencia = get_object_or_404(Convivencias, Codigo=codigo)
	convivencia.delete()
	messages.success(request, "Eliminado Correctamente")
	return redirect(to="convivencia")
#----------------------------------------------------------------------------------------------

#----------------------------------------------------------------------------------------------
#Mostrar, editar y eliminar informacion para docentes

def Listadosinfodocentes(request):
	Listadosinfodocentes=InformacionDocentes.objects.all()
	return render(request, "listainfodocentes.html",{"InformacionDocentes":Listadosinfodocentes})


def modificar_infodocentes(request, codigo):
	infodocentes = get_object_or_404(InformacionDocentes, idInformacion=codigo)

	data = {
	'form': informaciondocentesForm(instance=infodocentes)
	}

	if request.method == 'POST':
		formulario = informaciondocentesForm(data=request.POST, instance=infodocentes, files=request.FILES)
		if formulario.is_valid():
			formulario.save()
			messages.success(request, "Modificado Correctamente")
			data["mensaje"] = "informacion docentes Modificado"
			return redirect(to='infodocentes')
		
		else:
			#data["form"]=formulario
			data["mensaje"]="El archivo no existe"
			return redirect(to='infodocentes')
			data["form"]=formulario

	data["mensaje"] = "Existen errores en el formulario."
	data['form'].fields['idInformacion'].label = 'id Informacion'
	data['form'].fields['estudianteid'].label = 'Estudiante ID'
	data['form'].fields['Grado'].label = 'Grados'
	data['form'].fields['Enfermedades'].label = 'Enfermedades'
	data['form'].fields['ComportamientosHabituales'].label = 'Comportamientos Habituales'
	data['form'].fields['MedicacionyDosis'].label = 'Medicacion y Dosis'
	data['form'].fields['Recomendaciones'].label = 'Recomendaciones'
	
	return render(request, 'agregar_informaciondocentes.html', data)
	return render(request, 'modificarinfodocentes.html', data)


def eliminar_infodocentes(request, codigo):
	infodocentes = get_object_or_404(InformacionDocentes, idInformacion=codigo)
	infodocentes.delete()
	messages.success(request, "Eliminado Correctamente")
	return redirect(to="infodocentes")
#----------------------------------------------------------------------------------------------

#---------------------------------------------------------------------------------------------
#Mostrar lista comentario alumnos
def Listadoscomentariolumnos(request):
	Listadoscomentariolumnos=ComentariosAlumno.objects.all()
	return render(request, "listacomentarioalumno.html",{"ComentariosAlumno":Listadoscomentariolumnos})

def actualizar_nombre(sender, user, request, **kwargs):
	tu_instance, creado = ComentariosAlumno.object.get_or_create(usuario=user)
	if creado:
		tu_instance.nombre_usu = user.username
		tu_instance.save()

def Listadoscomentariodoscentes(request):
	Listadoscomentariodoscentes=ComentariosDoscentes.objects.all()
	return render(request, "listacomentariodoscente.html",{"ComentariosDoscentes":Listadoscomentariodoscentes})