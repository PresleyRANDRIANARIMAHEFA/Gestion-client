from django.urls import path
from .controllers import client_controller

urlpatterns = [
    path("", client_controller.liste_clients, name="liste_clients"),
    path("add/", client_controller.ajouter_client, name="ajouter_client"),
    path("delete/<int:id>/", client_controller.supprimer_client, name="supprimer_client"),
]