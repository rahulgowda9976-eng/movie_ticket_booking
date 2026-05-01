from src import database

class Admin:
    def add_movie(self, title, genre, duration, price):
        conn = database.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO Movies (title, genre, duration, price) VALUES (%s, %s, %s, %s)",
            (title, genre, duration, price)
        )
        conn.commit()
        conn.close()
        print(f"Movie '{title}' added successfully!")

    def view_movies(self):
        conn = database.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Movies")
        movies = cursor.fetchall()
        conn.close()
        return movies
