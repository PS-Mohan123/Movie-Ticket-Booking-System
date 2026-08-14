class Movie:
    def __init__(self, title, genre, price):
        self.__title = title
        self.__genre = genre
        self.__price = price

    def get_title(self):
        return self.__title

    def get_genre(self):
        return self.__genre

    def get_price(self):
        return self.__price

    def display_movie(self):
        print(f"Movie: {self.__title}")
        print(f"Genre: {self.__genre}")
        print(f"Ticket Price: ₹{self.__price}")


class RegularMovie(Movie):
    def calculate_price(self):
        return self.get_price()


class PremiumMovie(Movie):
    def calculate_price(self):
        return self.get_price() + 50