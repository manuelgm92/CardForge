from .models import Card
from django import forms
from django.contrib.auth.models import User

class FormTarjeta(forms.ModelForm):
    class Meta:
        model = Card
        
        fields = ["text", "translation"]  
        labels = {"text": "Palabra", "translation": "Traducción"}
        

class FormImportar(forms.Form):
    archivo = forms.FileField(label="Archivo CSV")

    def clean_archivo(self):
        archivo = self.cleaned_data["archivo"]
        if not archivo.name.lower().endswith(".csv"):
            raise forms.ValidationError("El archivo debe ser .csv")
        if archivo.size > 1024 * 1024:  # evita archivos enormes
            raise forms.ValidationError("El archivo no puede superar 1 MB.")
        return archivo