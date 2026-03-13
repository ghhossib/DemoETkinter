from Models.Clients import Clients
class ClientsController:

    @classmethod
    def get(cls):
        return Clients.select()

    @classmethod
    def show(cls, id):
        return Clients.get_or_none(id)

if __name__ == "__main__":
    print(ClientsController.get())