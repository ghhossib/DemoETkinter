

from Models.Base import *
from Connection.connect import *



class Clients(Base):
    nameid = CharField(primary_key=True)
    company = CharField()
    name = CharField()
    phone = CharField()
    email = CharField()
    address = CharField()
    date_registrations  = CharField()

    class Meta:
        table_name = 'clients'


if __name__ == "__main__":
    connect().create_tables([Clients])
