from django.shortcuts import render, redirect
from .models import Card
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.shortcuts import get_object_or_404
from django.contrib import messages
from .forms import FormTarjeta
import io, csv
from .forms import FormImportar
# Create your views here.

@login_required
def show_cards(request):
    cards = Card.objects.filter(user=request.user)
    return render(request, "profile.html", {"cards": cards})

@login_required
def add_card(request):
    if request.method == "POST":
        formulario = FormTarjeta(request.POST)
        if formulario.is_valid():
            tarjeta = formulario.save(commit=False) # crea el objeto sin guardarlo
            tarjeta.user = request.user  # asigna el usuario
            tarjeta.save()  # guarda el objeto

            messages.success(request, "Tarjeta añadida.")
            return redirect('profile')
    else:
        formulario = FormTarjeta()
            
    return render(request, "add_card.html", {"formulario": formulario})

@login_required
def editar_tarjeta(request, card_id):
    # user=request.user impide editar tarjetas ajenas cambiando el id de la URL
    tarjeta = get_object_or_404(Card, pk=card_id, user=request.user)

    if request.method == "POST":
        formulario = FormTarjeta(request.POST, instance=tarjeta)
        if formulario.is_valid():
            formulario.save()
            messages.success(request, "Tarjeta actualizada.")
            return redirect("profile")
    else:
        formulario = FormTarjeta(instance=tarjeta)  # precargado

    return render(request, "editar_tarjeta.html", {"formulario": formulario})

@login_required
@require_POST  # nunca se borra con un simple enlace (GET)
def borrar_tarjeta(request, card_id):
    tarjeta = get_object_or_404(Card, pk=card_id, user=request.user)
    tarjeta.delete()
    messages.success(request, "Tarjeta borrada.")
    return redirect("profile")

@login_required
@require_POST
def importar_tarjetas(request):
    formulario = FormImportar(request.POST, request.FILES)
    if not formulario.is_valid():
        for errores_campo in formulario.errors.values():
            for error in errores_campo:
                messages.error(request, error)
        return redirect("profile")

    try:
        contenido = formulario.cleaned_data["archivo"].read().decode("utf-8-sig")
        filas = list(csv.reader(io.StringIO(contenido, newline=""), delimiter=";"))
    except (UnicodeDecodeError, csv.Error):
        messages.error(request, "No se puede leer el archivo. Guárdalo como CSV UTF-8.")
        return redirect("profile")

    tarjetas = []
    errores = []
    for numero, fila in enumerate(filas, start=1):
        if not fila:  # salta líneas vacías
            continue
        if len(fila) != 2:
            errores.append(f"Línea {numero}: debe tener 2 columnas.")
            continue

        tarjeta = FormTarjeta({"text": fila[0], "translation": fila[1]})
        if tarjeta.is_valid():
            tarjeta.instance.user = request.user
            tarjetas.append(tarjeta.instance)
        else:
            errores.append(f"Línea {numero}: campo vacío o no válido.")

    if errores:
        for error in errores[:5]:  # como mucho 5, para no llenar la pantalla
            messages.error(request, error)
    elif not tarjetas:
        messages.error(request, "El archivo no contiene tarjetas.")
    else:
        Card.objects.bulk_create(tarjetas)
        messages.success(request, f"Tarjetas importadas: {len(tarjetas)}.")

    return redirect("profile")