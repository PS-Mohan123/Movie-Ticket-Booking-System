class Booking:
    def __init__(self, customer, movie, tickets):
        self.__customer = customer
        self.__movie = movie
        self.__tickets = tickets

    def calculate_total(self):
        return self.__movie.calculate_price() * self.__tickets

    def display_booking(self):
        print("\n===== BOOKING DETAILS =====")

        print(f"Customer: {self.__customer.get_name()}")
        print(f"Movie: {self.__movie.get_title()}")
        print(f"Tickets: {self.__tickets}")
        print(f"Total Amount: ₹{self.calculate_total()}")
