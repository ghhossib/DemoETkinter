from tkinter import *
from tkinter import ttk

from Controllers.OrdersController import *
from Views.EditView import EditView


class OrderViews(Tk):
    def __init__(self):
        super().__init__()
        # конфигурация окна
        self.title("Управление заказами")
        self.geometry("1200x500")
        # Раздел регитсрация пользователя
        self.reg_frame = ttk.Frame(self, borderwidth=1, relief=SOLID, padding=[8, 10])
        self.reg_frame.pack(anchor="center", fill =X, padx = 10, pady = 10)
        self.reg_title = ttk.Label(self.reg_frame, text='Создать заказ')
        self.reg_title.pack()
        # Логин
        self.login = ttk.Label(self.reg_frame, text="id заказа")
        self.login.pack(anchor="center")
        # окно ввода логина
        self.login_input = ttk.Entry(self.reg_frame)
        self.login_input.pack(anchor="center")
        # Пароль
        self.password = ttk.Label(self.reg_frame, text="клиент")
        self.password.pack(anchor="center")
        self.login_input = ttk.Entry(self.reg_frame)
        self.login_input.pack(anchor="center")
        # окно ввода ПаролЯ
        self.login = ttk.Label(self.reg_frame, text="дата заказа")
        self.login.pack(anchor="center")
        # окно ввода логина
        self.login_input = ttk.Entry(self.reg_frame)
        self.login_input.pack(anchor="center")
        self.login = ttk.Label(self.reg_frame, text="адресс приезда")
        self.login.pack(anchor="center")
        # окно ввода логина
        self.login_input = ttk.Entry(self.reg_frame)
        self.login_input.pack(anchor="center")
        self.login = ttk.Label(self.reg_frame, text="адресс уезда")
        self.login.pack(anchor="center")
        # окно ввода логина
        self.login_input = ttk.Entry(self.reg_frame)
        self.login_input.pack(anchor="center")
        self.login = ttk.Label(self.reg_frame, text="адресс уезда")
        self.login.pack(anchor="center")
        # окно ввода логина
        # окно ввода логина
        self.login_input = ttk.Entry(self.reg_frame)
        self.login_input.pack(anchor="center")
        self.login = ttk.Label(self.reg_frame, text="адресс уезда")
        self.login.pack(anchor="center")
        self.login_input = ttk.Entry(self.reg_frame)
        self.login_input.pack(anchor="center")
        # сообщение
        self.message = ttk.Label(self.reg_frame)
        self.message.pack(anchor="center")

        # определение кнопки
        self.button = ttk.Button(self.reg_frame, text="Создать")
        # self.button["command"] = self.button_clicked
        self.button.pack(anchor="center", expand=1)

        self.count_error = {}
        self.count = 0

        ########################################################3
        #Таблица
        # определяем столбцы
        columns = ("num_order", "id_client", "date_order","address_in","address_out","weight","volume","tariff_code","status")
        self.tree = ttk.Treeview(self, columns=columns, show="headings")
        self.tree.pack(fill=BOTH, expand=1)

        self.table()
        self.tree.bind("<<TreeviewSelect>>",self.item_selected)

        # # определение кнопки
        # self.button = ttk.Button(self, text="Обновить таблицу")
        # self.button["command"] = self.table
        # self.button.pack(anchor="center", expand=1)

    def table(self):

        #Очистить таблицу
        for item in self.tree.get_children():
            self.tree.delete(item)
        orders = OrdersController.get() # список пользователей (объект)
        list_orders = [] # список кортжей с инф-ей о пользователях
        for order in orders:
            # if order.ban:
            #     ban = "Заблокирован"
            # else:
            #     ban = "Разблокирован"
            list_orders.append(
                (order.num_order,
                 order.id_client.name,
                 order.date_order,
                 order.address_in,
                 order.address_out,
                 order.weight,
                 order.volume,
                 order.tariff_code,
                 order.status)
            )
        # зевсик по скрпту может давать сразу две бонуски подряд, я это знаю, я это видел
        # определяем заголовки
        self.tree.heading("num_order", text="номер заказа")
        self.tree.heading("id_client", text="клиент")
        self.tree.heading("date_order", text="дата заказа")
        self.tree.heading("address_in", text="адресс приезда")
        self.tree.heading("address_out", text="адресс уезда")
        self.tree.heading("weight", text="вес")
        self.tree.heading("volume", text="волюм")
        self.tree.heading("tariff_code", text="код тарифа")
        self.tree.heading("status", text="статус")
        # добавляем данные
        for person in list_orders:
            self.tree.insert("", END, values=person)

    def item_selected(self,event):
        self.item = self.tree.selection()[0] # Получить строку
        self.user_data = self.tree.item(self.item, "values")[0] # Получить данные из строки [0] - login
        user = EditView(self.user_data)


    def button_clicked(self):
        # Добавить метод авторизация
        # Если метод вернёт True - сообщение
        # Если метод вернёт False - сообщение
        self.log = self.login_input.get()
        self.pas = self.password_input.get()
        if self.log == '' or self.pas == '':
            self.message['text'] = 'Введите логин или пароль'
        elif  OrdersController.add(self.log) is not None:
            self.message['text'] = 'Пользователь с указанным логином уже существует'
        else:
            OrdersController.add(self.log,self.log,self.password)
            self.message['text'] = f'Пользователь с логином {self.log} создан'
            self.table()

if __name__ == "__main__":
    w = OrderViews()
    w.mainloop()