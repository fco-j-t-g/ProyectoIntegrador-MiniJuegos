from django import forms

from .models import (
    Juego,
    Comentario,
)


class JuegoForm(forms.ModelForm):

    class Meta:

        model = Juego

        fields = [
            "titulo",
            "descripcion",
            "genero",
            "imagen",
            "url_juego",
            "url_video",
            "destacado",
        ]

        labels = {
            "titulo": "Título",
            "descripcion": "Descripción",
            "genero": "Género",
            "imagen": "Portada",
            "url_juego": "URL del Juego",
            "url_video": "URL del Trailer",
            "destacado": "Destacar juego",
        }

        widgets = {
            "descripcion": forms.Textarea(
                attrs={
                    "rows": 5,
                }
            ),
            "url_juego": forms.URLInput(
                attrs={
                    "placeholder": "https://usuario.github.io/mi-juego/"
                }
            ),
            "url_video": forms.URLInput(
                attrs={
                    "placeholder": "https://youtube.com/..."
                }
            ),
        }

    def clean_titulo(self):

        titulo = self.cleaned_data["titulo"]

        if len(titulo.strip()) < 3:

            raise forms.ValidationError(
                "El título debe contener al menos 3 caracteres."
            )

        return titulo


class ComentarioForm(forms.ModelForm):

    class Meta:

        model = Comentario

        fields = [
            "contenido"
        ]

        widgets = {
            "contenido": forms.Textarea(
                attrs={
                    "rows": 4,
                    "placeholder": "Escribe un comentario..."
                }
            )
        }