from django import forms
from .models import (Juego, Comentario)

class JuegoForm(forms.ModelForm):
    class Meta:
        model = Juego
        fields = [
            "titulo",
            "descripcion",
            "genero",
            "imagen",
            "archivo",
            "url_descarga",
            "url_video",
            "destacado",
        ]
        labels = {
            "titulo": "Título",
            "descripcion": "Descripción",
            "genero": "Género",
            "imagen": "Portada",
            "archivo": "Archivo del juego",
            "destacado": "Destacar juego",
        }
    def clean_titulo(self):
        titulo = self.cleaned_data["titulo"]
        if len(titulo.strip()) < 3:
            raise forms.ValidationError("El título debe contener al menos 3 caracteres.")
        return titulo

class ComentarioForm(forms.ModelForm):
    class Meta:
        model = Comentario
        fields = ["contenido"]
        widgets = {
            "contenido": forms.Textarea(
                attrs={
                    "rows": 4,
                    "placeholder": "Escribe un comentario..."
                }
            )
        }