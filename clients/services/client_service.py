from ..repositories.client_repository import ClientRepository
from ..models import Client

class ClientService:

    def __init__(self):
        self.repo = ClientRepository()

    def lister_clients(self):
        return self.repo.get_all()

    def ajouter_client(self, nom, email, telephone):
        client = Client(nom=nom, email=email, telephone=telephone)
        return self.repo.save(client)

    def supprimer_client(self, id):
        return self.repo.delete(id)