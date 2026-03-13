from datetime import datetime
from Models.Base import *

from Models.Clients import Clients
from Models.Tariffs import Tariffs
from Models.Roles import Roles


class Orders(Base):
    num_order = PrimaryKeyField()
    id_client = ForeignKeyField(Clients, column_name='id_client')
    date_order = DateField()
    address_in = CharField()
    address_out = CharField()
    weight = IntegerField()
    volume = IntegerField()
    tariff_code = ForeignKeyField(Tariffs,column_name='tariff_code')
    status = CharField()

    class Meta:
        table_name = 'orders'


if __name__ == "__main__":
    print(connect().connect())
