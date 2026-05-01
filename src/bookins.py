from src import database

class Booking:
    def create_booking(self, user_id, movie_id, seats):
        conn = database.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO Bookings (user_id, movie_id, seats) VALUES (%s, %s, %s)",
            (user_id, movie_id, seats)
        )
        conn.commit()
        conn.close()
        print("Booking successful!")

    def view_bookings(self, user_id):
        conn = database.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Bookings WHERE user_id=%s", (user_id,))
        bookings = cursor.fetchall()
        conn.close()
        return bookings
