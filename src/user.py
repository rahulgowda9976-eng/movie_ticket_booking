from src import database

class User:
    def register(self, name, email, password):
        conn = database.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO Users (name, email, password) VALUES (%s, %s, %s)",
            (name, email, password)
        )
        conn.commit()
        conn.close()
        print(f"User '{name}' registered successfully!")

    def login(self, email, password):
        conn = database.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Users WHERE email=%s AND password=%s", (email, password))
        user = cursor.fetchone()
        conn.close()
        return user
