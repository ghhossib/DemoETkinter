from datetime import datetime
from Models.Base import *
from Connection.connect import *
from Models.Roles import Roles


class Users(Base):
    id = PrimaryKeyField()
    login = CharField(unique=True,max_length=150)
    password = CharField()
    ban = BooleanField(default=False)
    first_auth = BooleanField(default=True)
    created = DateTimeField(default=datetime.now())
    last_auth = DateTimeField(default=None)
    fullname = CharField()
    role_id = ForeignKeyField(Roles)

    class Meta:
        table_name = 'users'


if __name__ == "__main__":
    connect().create_tables([Users])
