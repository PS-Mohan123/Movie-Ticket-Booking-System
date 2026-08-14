class Customer:
    def __init__(self, name, phone):
        self.__name = name
        self.__phone = phone

    def get_name(self):
        return self.__name

    def get_phone(self):
        return self.__phone

    def display_customer(self):
        print(f"Customer Name: {self.__name}")
        print(f"Phone Number: {self.__phone}")