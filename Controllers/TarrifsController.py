from Models.Tariffs import Tariffs
class TarrifsController:

    @classmethod
    def get(cls):
        return Tariffs.select()

    @classmethod
    def show(cls, id):
        return Tariffs.get_or_none(id)

if __name__ == "__main__":
    pass