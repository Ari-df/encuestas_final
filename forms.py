from django import forms
from .models import Pregunta, Opcion

class PreguntaForm(forms.ModelForm):
    class Meta:
        model = Pregunta
        fields = ['texto']
        widgets = {
            'texto': forms.TextInput(attrs={
                'placeholder': '¿Quién debería ser el próximo presidente del Perú?',
                'style': 'width:100%; padding:8px;'
            })
        }
        labels = {
            'texto': 'Pregunta electoral'
        }

    def clean_texto(self):
        texto = self.cleaned_data.get('texto')
        if not texto or texto.strip() == '':
            raise forms.ValidationError('La pregunta no puede estar vacía.')
        if len(texto.strip()) < 10:
            raise forms.ValidationError('La pregunta debe tener al menos 10 caracteres.')
        return texto.strip()


class OpcionForm(forms.ModelForm):
    class Meta:
        model = Opcion
        fields = ['pregunta', 'texto']
        widgets = {
            'texto': forms.TextInput(attrs={
                'placeholder': 'Nombre del candidato',
                'style': 'width:100%; padding:8px;'
            })
        }
        labels = {
            'pregunta': 'Encuesta',
            'texto': 'Nombre del candidato'
        }

    def clean_texto(self):
        texto = self.cleaned_data.get('texto')
        if not texto or texto.strip() == '':
            raise forms.ValidationError('El nombre del candidato no puede estar vacío.')
        return texto.strip()