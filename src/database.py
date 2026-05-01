import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",       # Change if needed
        user="root",            # Your MySQL username
        password="root",        # Your MySQL password
        database="movie_booking"
    )

def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

    # Movies table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Movies (
        id INT AUTO_INCREMENT PRIMARY KEY,
        title VARCHAR(100) NOT NULL,
        genre VARCHAR(50),
        duration INT,
        price DECIMAL(10,2)
    )
    """)

    # Users table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Users (
        id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(100) NOT NULL,
        email VARCHAR(100) UNIQUE NOT NULL,
        password VARCHAR(100) NOT NULL
    )
    """)

    # Bookings table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Bookings (
        id INT AUTO_INCREMENT PRIMARY KEY,
        user_id INT,
        movie_id INT,
        seats INT,
        timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (user_id) REFERENCES Users(id) ON DELETE CASCADE,
        FOREIGN KEY (movie_id) REFERENCES Movies(id) ON DELETE CASCADE
    )
    """)

    conn.commit()
    conn.close()
