from django.urls import path
from . import views

urlpatterns = [
    path('profile/', views.show_cards, name='profile'),
    path('add_card/', views.add_card, name='add_card'),
    path("tarjetas/<int:card_id>/editar/", views.editar_tarjeta, name="editar_tarjeta"),
    path("tarjetas/<int:card_id>/borrar/", views.borrar_tarjeta, name="borrar_tarjeta"),
    path("tarjetas/importar/", views.importar_tarjetas, name="importar_tarjetas"),
    ]