from django import forms
from .models import Acudientes,Admin,blogalumno, Estudiantes, HistorialFamiliar,  RegistrosCita,  DiagnosticoEPS, trastorno, Convivencias, InformacionDocentes, ComentariosDoscentes, ComentariosAlumno



class PsicologiaForm(forms.ModelForm):

	class Meta:
		model = Admin
		fields = '__all__'

class EstudianteForm(forms.ModelForm):

	class Meta:
		model = Estudiantes
		fields = '__all__'

class AcudienteForm(forms.ModelForm):

	class Meta:
		model = Acudientes
		fields = '__all__'
		
class HistorialfamiliarForm(forms.ModelForm):

	class Meta:
		model = HistorialFamiliar
		fields = '__all__'
		
class RegistrocitaForm(forms.ModelForm):

	class Meta:
		model = RegistrosCita
		fields = '__all__'
		

class DiagnosticoEPSForm(forms.ModelForm):

	class Meta:
		model = DiagnosticoEPS
		fields = '__all__'
		widgets = { 

			'Trastorno': forms.CheckboxSelectMultiple(),
		}

class trastornoForm(forms.ModelForm):

	class Meta:
		model = trastorno
		fields = '__all__'



class convivenciasForm(forms.ModelForm):

	class Meta:
		model = Convivencias
		fields = '__all__'

class informaciondocentesForm(forms.ModelForm):

	class Meta:
		model = InformacionDocentes
		fields = '__all__'

class ComentariosDoscentesForm(forms.ModelForm):

	class Meta:
		model = ComentariosDoscentes
		fields = '__all__'

class ComentariosAlumnoForm(forms.ModelForm):

	class Meta:
		model = ComentariosAlumno
		fields = '__all__'

class BlogAlumnosForm(forms.ModelForm):

	class Meta:
		model = blogalumno
		fields = '__all__'