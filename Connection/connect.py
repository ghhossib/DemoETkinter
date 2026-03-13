from peewee import *
#функция подключения к БД
def connect():
    mysql_db = MySQLDatabase('StamovN33_cargo_tax',
                             user='StamovN33',
                             password='StamovN33',
                             host='10.11.13.115',
                             port=3306)
    return mysql_db

if __name__ == "__main__":
    print(connect().connect())
