from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
# Create your views here.


def inicio(request):
    return redirect('login')

def login_usuario(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('show_cards')
        else:
            return render(request, "login.html", {"error": "Credenciales incorrectas."})
    return render(request, "login.html")

def registro(request):
    if request.method== "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        if password == confirm_password:
            if not User.objects.filter(username=username).exists():
                User.objects.create_user(username=username, password=password)
                return redirect('login')
            else:
                return render(request, "registro.html", {"error": "El usuario ya existe."})
        else:
            return render(request, "registro.html", {"error": "Las contraseñas no coinciden."})
    return render(request, "registro.html")

def logout_usuario(request):
    logout(request)
    return redirect('login')