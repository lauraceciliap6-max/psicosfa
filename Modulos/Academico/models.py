from django.db import models
from django.utils import timezone
#from fpdf import FPDF
from django.conf import settings, os


#Tablas que puede editar el superusuario creador del programa,
#Esta tabla no se relaciona con ninguna

class Colegio(models.Model):
    CodigoColegio=models.CharField(max_length=10, primary_key=True)
    NombreColegio=models.CharField(max_length=50)
    CiudadColegio=models.CharField(max_length=50)
    DireccionColegio=models.CharField(max_length=15)
    RazonSocialColegio=models.CharField(max_length=15)
    ContactoColegio=models.CharField(max_length=15)
    NombreRectorColegio=models.CharField(max_length=40)
    EspecialidadColegio=models.CharField(max_length=60)
    HorariosdeClase=models.CharField(max_length=15)
    Categoria=models.CharField(max_length=10)
    ServiciosInstitucionales=models.CharField(max_length=200)

    def __str__(self):
        txt="{0} {1}, {2}"
        return txt.format(self.CodigoColegio, self.NombreColegio, self.CiudadColegio, self.DireccionColegio, self.RazonSocialColegio, self.ContactoColegio, self.NombreRectorColegio, self.EspecialidadColegio, self.HorariosdeClase, self.Categoria, self.ServiciosInstitucionales) 

#Tablas que solo puede editar el coordinador o superior de la psiologa
    
class Psicologia(models.Model):
    CedulaPsicologa=models.CharField(max_length=10, primary_key=True)
    NombrePsicologa=models.CharField(max_length=50)
    ApellidosPsicologa=models.CharField(max_length=50)
    FechadeNacimiento=models.DateField()
    DireccionPsicologa=models.CharField(max_length=40)
    ContactoPsicologa=models.CharField(max_length=15)
    NombreColegio=models.CharField(max_length=40)
    CorreoPsicologa=models.CharField(max_length=60)
    NiveldeEducacion=models.CharField(max_length=100)

    def __str__(self):
        txt="{0} {1}, {2}"
        return txt.format(self.CedulaPsicologa, self.NombrePsicologa, self.ApellidosPsicologa, self.FechadeNacimiento, self.DireccionPsicologa, self.ContactoPsicologa, self.CorreoPsicologa, self.NiveldeEducacion)    

#Tablas que puede editar la psicologa
    
class Estudiantes(models.Model):
    IdentificacionEstudiante=models.CharField(max_length=10, primary_key=True)
    NombreEstudiante=models.CharField(max_length=50, null=True)
    DireccionEstudiante=models.CharField(max_length=50, null=True)
    CelularEstudiante=models.CharField(max_length=15, null=True)
    GradoEstudiante=models.CharField(max_length=6, null=True)
    EdadEstudiante=models.CharField(max_length=6, null=True)
    fechadenacimientoEstudiante=models.DateField()
    genero=[
        ('M','Masculino'),
        ('F', 'Femenino'),
        ('O', 'Otros')
    ]
    gender=models.CharField(max_length=1, choices=genero)
    CedulaPadre=models.CharField(max_length=10, null=True)
    NombrePadre=models.CharField(max_length=50, null=True)
    DireccionPadre=models.CharField(max_length=50, null=True)
    CelularPadre=models.CharField(max_length=15, null=True)
    CorreoPadre=models.CharField(max_length=15, null=True)
    OcupacionPadre=models.CharField(max_length=15, null=True)
    FechadenacimientoPadre=models.DateField(null=True)
    generopadre=[
        ('M','Masculino'),
        ('F', 'Femenino'),
        ('O', 'Otros')
    ]
    genderpadre=models.CharField(max_length=1, choices=generopadre, null=True)
    CedulaMadre=models.CharField(max_length=10, null=True)
    NombreMadre=models.CharField(max_length=50, null=True)
    DireccionMadre=models.CharField(max_length=50, null=True)
    CelularMadre=models.CharField(max_length=15, null=True)
    CorreoMadre=models.CharField(max_length=15, null=True)
    OcupacionMadre=models.CharField(max_length=15, null=True)
    FechadenacimientoMadre=models.DateField(null=True)
    generomadre=[
        ('M','Masculino'),
        ('F', 'Femenino'),
        ('O', 'Otros')
    ]
    gendermadre=models.CharField(max_length=1, choices=generomadre, null=True)
    nombre_usu = models.CharField(max_length=20, null=True)
    contrasena = models.CharField(max_length=25, null=True)
    rol = models.CharField(max_length=25, default="Estudiante", editable=False, null=True)
    imagen = models.FileField(upload_to='img_estudiante/', verbose_name='Foto de perfil del estudiante', null=True)
   

    def __str__(self):
        txt="{0} {1}, {2}"
        return txt.format(self.IdentificacionEstudiante, self.NombreEstudiante,  self.GradoEstudiante)

    
class Acudientes(models.Model):
    CedulaAcudiente=models.CharField(max_length=10, primary_key=True)
    NombreAcudiente=models.CharField(max_length=50, null=True)
    DireccionAcudiente=models.CharField(max_length=50, null=True)
    CelularAcudiente=models.CharField(max_length=15, null=True)
    CorreoAcudiente=models.CharField(max_length=15, null=True)
    OcupacionAcudiente=models.CharField(max_length=15, null=True)
    FechadenacimientoAcudiente=models.DateField()
    genero=[
        ('M','Masculino'),
        ('F', 'Femenino'),
        ('O', 'Otros')
    ]
    gender=models.CharField(max_length=1, choices=genero)
    estudiante=models.ForeignKey(Estudiantes, null=True, blank=False, on_delete=models.CASCADE)


    def __str__(self):
        txt="{0} {1}, {2}"
        return txt.format(self.estudiante.NombreEstudiante,self.CedulaAcudiente, self.NombreAcudiente, self.DireccionAcudiente, self.CelularAcudiente, self.FechadenacimientoAcudiente, self.genero, self.OcupacionAcudiente, self.CorreoAcudiente)
    

   

class Programacion(models.Model):
    CodigoCita=models.CharField(max_length=10, primary_key=True)
    FechadeCita=models.DateField()
    HoradeCita=models.CharField(max_length=50)
    DuraciondeCita=models.CharField(max_length=15)
    estudianteid=models.ForeignKey(Estudiantes, null=True, blank=False, on_delete=models.CASCADE)

    def __str__(self):
        txt="{0} {1}, {2}"
        return txt.format(self.estudianteid.NombreEstudiante, self.CodigoCita, self.FechadeCita, self.HoradeCita, self.DuraciondeCita, self.estudianteid)
    
class RegistrosCita(models.Model):
    numeroregistrocita=models.CharField(max_length=10, primary_key=True)
    tematratado=models.CharField(max_length=100, null=True)
    estudianteid=models.ForeignKey(Estudiantes, null=True, blank=False, on_delete=models.CASCADE)
    resumen=models.CharField(max_length=200)
    valoracionfinal=models.CharField(max_length=100)

    def __str__(self):
        txt="{0} {1}, {2}"
        return txt.format(self.estudianteid.NombreEstudiante,  self.numeroregistrocita, self.tematratado, self.resumen, self.valoracionfinal)
    
class HistorialFamiliar(models.Model):
    idhistorial=models.CharField(max_length=10, primary_key=True)
    estudianteid=models.ForeignKey(Estudiantes, null=True, blank=False, on_delete=models.CASCADE)
    Acudientesid=models.ForeignKey(Acudientes, null=True, blank=False, on_delete=models.CASCADE)
    trastornospadre=[
        ('Adicciones','Adicciones'),
        ('Trastornos psicologicos', 'Trastornos psicologicos'),
        ('Historial de abuso', 'Historial de abuso'),
        ('Otros', 'Otros'),
        ('Ninguno', 'Ninguno')
    ]
    trastornopadre=models.CharField(max_length=100, null=True, choices=trastornospadre)
    trastornosmadre=[
        ('Adicciones','Adicciones'),
        ('Trastornos psicologicos', 'Trastornos psicologicos'),
        ('Historial de abuso', 'Historial de abuso'),
        ('Otros', 'Otros'),
        ('Ninguno', 'Ninguno')
    ]
    trastornomadre=models.CharField(max_length=100, null=True, choices=trastornosmadre)
    Especifiquesuseleccion=models.CharField(max_length=200)
    Miembrosconlosquevive=models.CharField(max_length=100, null=True)
    def __str__(self):
        txt="{0} {1}, {2}"
        return txt.format(self.estudianteid.NombreEstudiante, self.padresid.IdentificacionRegistroPadres, self.idhistorial, self.trastornopadre,self.trastornomadre, self.Especifiquesuseleccion, self.Miembrosconlosquevive)

#este es un campo extra para crear check box para diagnostico eps
class trastorno(models.Model):
    nombre=models.CharField(max_length=50)
    def __str__(self):
        txt="{}"
        return txt.format(self.nombre)
    
#Continua con las tablas que puede editar la psicologa    
class DiagnosticoEPS(models.Model):
    idRegistroEPS=models.CharField(max_length=10, primary_key=True)
    estudianteid=models.ForeignKey(Estudiantes, null=True, blank=False, on_delete=models.CASCADE)
    Medicamentos=models.CharField(max_length=100, null=True)
    Procesospsicologiaopsiquiatria=models.CharField(max_length=100, null=True)
    NombreMedicamento=models.CharField(max_length=100, null=True)
    DosisMedicacion=models.CharField(max_length=150, null=True)
    EnfermedadDiagnosticada=models.CharField(max_length=150, null=True)
    Observaciones=models.CharField(max_length=250, null=True)
    Concejos=models.CharField(max_length=250, null=True)
    pdf = models.FileField(upload_to='pdf/', verbose_name='PDF sobre diagnosticos', null=True)
    def __str__(self):
        txt="{0} {1}, {2}"
        return txt.format(self.NombreMedicamento, self.DosisMedicacion, self.EnfermedadDiagnosticada, self.Observaciones, self.Concejos, self.estudianteid.NombreEstudiante, self.Trastorno, self.idRegistroEPS)
        
class Convivencias(models.Model):
    Codigo=models.CharField(max_length=10, primary_key=True)
    Grados=models.CharField(max_length=100, null=True)
    DocentesyAdministrativosPresentes=models.CharField(max_length=150, null=True)
    TemaaTratar=models.CharField(max_length=150, null=True)
    ActividadesRealizadas=models.CharField(max_length=250, null=True)
    CostoTotalSalida=models.CharField(max_length=250, null=True)
    ResumendeConvivencias=models.CharField(max_length=150, null=True)
    ProblemasDestacados=models.CharField(max_length=150, null=True)
    ApuntesExtra=models.CharField(max_length=250, null=True)
    Inconvenientes=models.CharField(max_length=250, null=True)
    
    
    def __str__(self):
        txt="{0} {1}, {2}"
        return txt.format(self.Codigo, self.DocentesyAdministrativosPresentes, self.Grados, self.TemaaTratar, self.ActividadesRealizadas, self.CostoTotalSalida, self.ResumendeConvivencias, self.ProblemasDestacados, self.ApuntesExtra, self.Inconvenientes)
        
#Tablas Informativas que solo edita la psicologa
    
class InformacionDocentes(models.Model):
    idInformacion=models.CharField(max_length=10, primary_key=True)
    estudianteid=models.ForeignKey(Estudiantes, null=True, blank=False, on_delete=models.CASCADE)
    Grado=models.CharField(max_length=100, null=True)
    Enfermedades=models.CharField(max_length=150, null=True)
    ComportamientosHabituales=models.CharField(max_length=150, null=True)
    MedicacionyDosis=models.CharField(max_length=250, null=True)
    Recomendaciones=models.CharField(max_length=250, null=True)

    def __str__(self):
        txt="{0} {1}, {2}"
        return txt.format(self.idInformacion, self.MedicacionyDosis, self.Grado, self.Enfermedades, self.ComportamientosHabituales, self.estudianteid.NombreEstudiante, self.Recomendaciones)
        
#Formularios que puede subir el doscente
class ComentariosDoscentes(models.Model):
    idcomentario = models.IntegerField( primary_key=True)  # Auto-incrementing primary key
    estudianteid=models.ForeignKey(Estudiantes, null=True, blank=False, on_delete=models.CASCADE)
    doscente=models.CharField(max_length=50, null=True, editable=False)
    Espaciodelproblema=models.CharField(max_length=50, null=True)
    Comentario=models.CharField(max_length=100, null=True)

    def __str__(self):
        txt="{0} {1}, {2}"
        return txt.format(self.idcomentario, self.Comentario, self.estudianteid)
        
#Formularios que puede subir el alumno    
class ComentariosAlumno(models.Model):
    idcomentario = models.IntegerField( primary_key=True)  # Auto-incrementing primary key
    estudiante=models.CharField(max_length=50, null=True, editable=False)
    Espaciodelproblema=models.CharField(max_length=50, null=True)
    Comentario=models.CharField(max_length=100, null=True)

    def __str__(self):
        txt="{0} {1}"
        return txt.format(self.idcomentario, self.Comentario, )
        
class Admin(models.Model):
    cedula_admin = models.CharField(max_length=15, primary_key=True)
    nombre_admin = models.CharField(max_length=70)
    nombre_usu = models.CharField(max_length=20)
    contrasena = models.CharField(max_length=25)
    rol = models.CharField(max_length=25, default="Administrador", editable=False)
    FechadeNacimiento=models.DateField(null=True)
    DireccionPsicologa=models.CharField(max_length=40, null=True)
    ContactoPsicologa=models.CharField(max_length=15, null=True)
    NombreColegio=models.CharField(max_length=40, null=True)
    CorreoPsicologa=models.CharField(max_length=60, null=True)
    NiveldeEducacion=models.CharField(max_length=100, null=True)
    
class Profesor(models.Model):
    cedula_profesor = models.CharField(max_length=15, primary_key=True)
    nombre_profesor = models.CharField(max_length=70)
    nombre_usu = models.CharField(max_length=20)
    contrasena = models.CharField(max_length=25)
    rol = models.CharField(max_length=25, default="Profesor", editable=False)

class superadmin(models.Model):
    cedula_superadmin = models.CharField(max_length=15, primary_key=True)
    nombre_superadmin = models.CharField(max_length=70, null=True)
    nombre_usu = models.CharField(max_length=20, null=True)
    contrasena = models.CharField(max_length=25, null=True)
    rol = models.CharField(max_length=25, default="SuperAdministrador", editable=False)
    
class blogalumno(models.Model):
    idalumnosblog = models.CharField(max_length=15, primary_key=True)
    Titulo = models.CharField(max_length=20, null=True)
    imagen = models.FileField(upload_to='img_estudiante/', verbose_name='Foto de perfil del estudiante', null=True)
    encabezado = models.CharField(max_length=40, null=True)
    texto = models.CharField(max_length=500, null=True)