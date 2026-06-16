from ..models import Client

class ClientRepository:

    def get_all(self):
        return Client.objects.all()

    def get_by_id(self, id):
        return Client.objects.get(id=id)

    def save(self, client):
        client.save()
        return client

    def delete(self, id):
        Client.objects.filter(id=id).delete()