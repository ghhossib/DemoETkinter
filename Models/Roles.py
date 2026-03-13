from Models.Base import *

class Roles(Base):
    id = PrimaryKeyField()
    name = CharField(unique=True, max_length=100)

    class Meta:
        table_name = 'roles'


if __name__ == "__main__":
    connect().create_tables([Roles])
