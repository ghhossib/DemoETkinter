from Models.Orders import Orders

class OrdersController:
    @classmethod
    def get(cls):
        return Orders.select()

    @classmethod
    def show(cls, id):
        return Orders.get_or_none(id)

    @classmethod
    def add(cls, num_order,id_client, date_order,address_in,address_out,weight,volume,tariff_code,status):
        Orders.create(
            num_order=num_order,
            id_client=id_client,
            date_order=date_order,
            address_in=address_in,
            address_out=address_out,
            weight=weight,
            volume=volume,
            tariff_code=tariff_code,
            status=status
        )
    @classmethod
    def update(cls, id, **filds):
        for key, value in filds.items():
            Orders.update({key: value}).where(Orders.num_order == id).execute()

if __name__ == "__main__":
    print(OrdersController.get())