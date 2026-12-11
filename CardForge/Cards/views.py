from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from .models import Card
from django.contrib.auth.decorators import login_required

# Create your views here.

@login_required
def show_cards(request):
    cards = Card.objects.filter(user=request.user)
    return render(request, "profile.html", {"cards": cards})

@login_required
def add_card(request):
    if request.method == "POST":
        text = request.POST.get("text")
        translation = request.POST.get("translation")
        Card.objects.create(user=request.user, text=text, translation=translation)
        return redirect('profile')
    return render(request, "add_card.html")