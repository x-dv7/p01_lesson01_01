"""Модуль с классами приложения lesson01-01."""

class CustomerDataClass:
    """CustomerDataClass - класс для хранения данных о заказчике.
    
    Attributes:
        CustomerId (int): Идентификатор заказчика.
        CustomerName (str): Название заказчика.
        Orders (list): Список заказов.
    """  
    def __init__(self, customer_id, customer_name):
        """Конструктор класса CustomerDataClass.
        
        Args:
            customer_id (int): Идентификатор заказчика.
            customer_name (str): Название заказчика.
        """
        self.CustomerId = customer_id
        self.CustomerName = customer_name
        self.Orders = []

    def add_order(self, order_object):
        """Добавляет заказ в список заказов клиента.
        
        Args:
            order_object (OrderDataClass): экземпляр класса OrderDataClass
        """
        self.Orders.append(order_object)

    def get_total_amount(self):
        """Returns total amount of all orders of the customer."""
        total = 0
        for o in self.Orders:
            total = total + o.amount
        return total


class OrderDataClass:
    """OrderDataClass - класс для хранения данных о заказе.
    
    Attributes:
        orderId (int): The unique identifier for the order.
    """  
    def __init__(self, order_id, amount):
        """Constructor for OrderDataClass.
        
        Args:
            order_id (int): The unique identifier for the order.
            amount (int): The total amount of the order.
        """
        self.orderId = order_id
        self.amount = amount


def calculate_discount(customer_obj):
    """Calculates a discount for a customer based on their total amount of orders.
    
    If the total amount of all orders of the customer is greater than 1000, a discount of 10% of the total amount is calculated.
    Otherwise, the discount is 0.
    
    Args:
        customer_obj (CustomerDataClass): Instance of CustomerDataClass.
    
    Returns:
        float: Discount amount.
    """
    total_amount = customer_obj.get_total_amount()
    if total_amount > 1000:  # noqa: SIM108
        discount = total_amount * 0.1
    else:
        discount = 0
    return discount


def print_customer_report(customer_obj):
    """Prints a customer report for a given customer object.
    
    Prints the customer name, number of orders, total amount of all orders,
    the discount and the average order value.
    """
    print('Customer Report for:', customer_obj.CustomerName)
    print('Total Orders:', len(customer_obj.Orders))
    print('Total Amount:', customer_obj.GetTotalAmount())
    print('Discount:', calculate_discount(customer_obj))
    print('Average Order:', customer_obj.GetTotalAmount() / len(customer_obj.Orders))


def main_program():
    """Main program.
    
    Main program that creates two customers, adds two orders to the first and
    then prints a customer report for both.
    """
    c1 = CustomerDataClass(1, 'SAP Customer')
    o1 = OrderDataClass(101, 500)
    o2 = OrderDataClass(102, 800)
    c1.add_order(o1)
    c1.add_order(o2)

    print_customer_report(c1)

    c2 = CustomerDataClass(2, 'Empty Customer')
    print_customer_report(c2)


main_program()
