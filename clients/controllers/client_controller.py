from django.shortcuts import render, redirect
from ..services.client_service import ClientService

service = ClientService()

# LISTE CLIENTS
def liste_clients(request):
    clients = service.lister_clients()
    return render(request, "clients/list.html", {"clients": clients})

# AJOUT CLIENT
def ajouter_client(request):
    if request.method == "POST":
        nom = request.POST.get("nom")
        email = request.POST.get("email")
        telephone = request.POST.get("telephone")

        service.ajouter_client(nom, email, telephone)
        return redirect("liste_clients")

    return render(request, "clients/add.html")

# SUPPRESSION CLIENT
def supprimer_client(request, id):
    service.supprimer_client(id)
    return redirect("liste_clients")