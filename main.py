from movie import RegularMovie, PremiumMovie
from customer import Customer
from booking import Booking


def display_movies(movies):
    print("\n===== AVAILABLE MOVIES =====")

    for i, movie in enumerate(movies, start=1):
        print(f"{i}. {movie.get_title()}")
        print(f"   Genre: {movie.get_genre()}")
        print(f"   Ticket Price: ₹{movie.calculate_price()}")
        print()


def book_ticket(movies):
    name = input("Enter customer name: ")
    phone = input("Enter phone number: ")

    display_movies(movies)

    try:
        choice = int(input("Select movie number: "))

        if choice < 1 or choice > len(movies):
            print("Invalid movie selection.")
            return None

        tickets = int(input("Enter number of tickets: "))

        if tickets <= 0:
            print("Number of tickets must be greater than 0.")
            return None

        selected_movie = movies[choice - 1]

        customer = Customer(name, phone)

        booking = Booking(customer, selected_movie, tickets)

        total = booking.calculate_total()

        print("\n===== BOOKING SUCCESSFUL =====")
        print(f"Customer: {customer.get_name()}")
        print(f"Movie: {selected_movie.get_title()}")
        print(f"Tickets: {tickets}")
        print(f"Total Amount: ₹{total}")

        return booking

    except ValueError:
        print("Please enter a valid number.")
        return None


def main():
    movies = [
        RegularMovie("Avengers", "Action", 200),
        PremiumMovie("Interstellar", "Sci-Fi", 220),
        RegularMovie("Inception", "Thriller", 180),
        PremiumMovie("Avatar", "Adventure", 250)
    ]

    current_booking = None

    while True:
        print("\n==============================")
        print(" MOVIE TICKET BOOKING SYSTEM")
        print("==============================")
        print("1. View Movies")
        print("2. Book Ticket")
        print("3. View Booking")
        print("4. Cancel Booking")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            display_movies(movies)

        elif choice == "2":
            current_booking = book_ticket(movies)

        elif choice == "3":
            if current_booking:
                current_booking.display_booking()
            else:
                print("No booking available.")

        elif choice == "4":
            if current_booking:
                current_booking = None
                print("Booking cancelled successfully.")
            else:
                print("No booking to cancel.")

        elif choice == "5":
            print("Thank you for using the Movie Ticket Booking System!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()