

from Models.Base import *
from Connection.connect import *



class Tariffs(Base):
    code_tarrif = CharField(primary_key=True)
    name_tarrif = CharField()
    price_for_km = CharField()
    price_for_hour = CharField()
    minimal_order = CharField()


    class Meta:
        table_name = 'tariffs'


if __name__ == "__main__":
    connect().create_tables([Tariffs])
