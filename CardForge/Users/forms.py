from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.core.validators import RegexValidator        

class FormRegistro(forms.ModelForm):
    username = forms.CharField(
        max_length=30, 
        min_length=5,
        label='Nombre de usuario',
        error_messages={
            "min_length": "El nombre de usuario debe tener al menos %(limit_value)d caracteres.",
            "max_length": "El nombre de usuario no puede superar los %(limit_value)d caracteres.",
        },
        )
    password = forms.CharField(
        max_length=128, 
        min_length=8, 
        strip=False,
        widget=forms.PasswordInput(), 
        label='Contraseña',
        error_messages={
            "min_length": "La contraseña debe tener al menos %(limit_value)d caracteres.",
        },
        validators=[
            RegexValidator(
                regex=r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d).+$",  # admite símbolos
                # Sin mencionar la longitud: de eso ya avisa min_length
                message="La contraseña debe incluir una mayúscula, una minúscula y un número.",
            )
        ]
        )
    confirm_password = forms.CharField(
        strip=False, widget=forms.PasswordInput(), label='Confirmar contraseña'
    )

    class Meta:
        model = User
        fields = ['username']
        labels = {'username': 'Nombre de usuario'}

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")

        if confirm_password and self.data.get("password") != confirm_password:
            self.add_error('confirm_password', "Las contraseñas no coinciden.") 
        elif password:
            try:
                validate_password(password, User(username=cleaned_data.get("username")))
            except ValidationError as e:
                self.add_error('password', e)
        
        return cleaned_data
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password"])
        if commit:
            user.save()
        return user