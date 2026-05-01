from src import database
from src.admin import Admin
from src.user import User
from src.bookins import Booking

def main():
    database.create_tables()

    admin1 = Admin()   # Create an Admin object
    user1 = User()     # Create a User object
    booking1 = Booking()  # Create a Booking object

    while True:
        print("\n--- Movie Ticket Booking System ---")
        print("1. Admin - Add Movie")
        print("2. Admin - View Movies")
        print("3. User - Register")
        print("4. User - Login & Book Ticket")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            title = input("Enter the movie title: ")
            genre = input("Enter the movie genre: ")
            duration = int(input("Enter the movie duration: "))
            price = float(input("Enter the movie price: "))
            admin1.add_movie(title, genre, duration, price)

        elif choice == '2':
            movies = admin1.view_movies()
            for m in movies:
                print(m)

        elif choice == '3':
            username = input("Enter your username: ")
            email = input("Enter the email: ")
            password = input("Enter the password: ")
            user1.register(username, email, password)

        elif choice == '4':
            email = input("Enter your email: ")
            password = input("Enter your password: ")
            logged_in_user = user1.login(email, password)
            if logged_in_user:
                print(f"Welcome {logged_in_user[1]}!")
                movie_id = int(input("Enter Movie ID to book: "))
                seats = int(input("Number of seats: "))
                booking1.create_booking(logged_in_user[0], movie_id, seats)

                print("\nYour Bookings:")
                for b in booking1.view_bookings(logged_in_user[0]):
                    print(b)
            else:
                print("Invalid login!")

        elif choice == '5':
            print("Exiting the system")
            break
        else:
            print("Invalid choice, please try again")

if __name__ == "__main__":
    main()


        
