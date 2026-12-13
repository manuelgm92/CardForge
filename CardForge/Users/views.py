from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from .forms import FormRegistro
from django.contrib import messages
# Create your views here.


def inicio(request):
    return redirect('login')

def login_usuario(request):
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")
        
        if not username or not password:
            return render(request, "login.html", {"error": "Por favor, complete todos los campos."})
        
        user = authenticate(request, username=username, password=password)
        
            
        if user is not None:
            login(request, user)
            return redirect('profile')
        else:
            return render(request, "login.html", {"error": "Credenciales incorrectas."})
    return render(request, "login.html")

def registro(request):
    if request.method== "POST":
        formulario = FormRegistro(request.POST)
        if formulario.is_valid():
            formulario.save()
            messages.success(request, "Cuenta creada. Ya puedes iniciar sesión.")
            return redirect('login')
    else:
        formulario = FormRegistro()  # formulario vacío en GET
        
    return render(request, "registro.html", {"formulario": formulario})

def logout_usuario(request):
    logout(request)
    return redirect('login')

