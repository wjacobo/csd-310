
"""Module 6.2 - Movies Database Queries"""

from pathlib import Path
import mysql.connector
from dotenv import dotenv_values

# Use the login settings from Module 5.
env_file = Path(__file__).resolve().parent.parent / "module-5" / ".env"
secrets = dotenv_values(env_file)

config = {
    "user": secrets["USER"],
    "password": secrets["PASSWORD"],
    "host": secrets["HOST"],
    "database": secrets["DATABASE"]
}

db = None
cursor = None

try:
    db = mysql.connector.connect(**config)
    cursor = db.cursor()

    # Query 1: Display all studio records.
    print("\n-- DISPLAYING Studio RECORDS --")
    cursor.execute("SELECT * FROM studio ORDER BY studio_id")
    studios = cursor.fetchall()

    for studio in studios:
        print("Studio ID: {}".format(studio[0]))
        print("Studio Name: {}\n".format(studio[1]))

    # Query 2: Display all genre records.
    print("-- DISPLAYING Genre RECORDS --")
    cursor.execute("SELECT * FROM genre ORDER BY genre_id")
    genres = cursor.fetchall()

    for genre in genres:
        print("Genre ID: {}".format(genre[0]))
        print("Genre Name: {}\n".format(genre[1]))

    # Query 3: Display films shorter than two hours.
    print("-- DISPLAYING Short Film RECORDS --")
    cursor.execute(
        "SELECT film_name, film_runtime FROM film "
        "WHERE film_runtime < 120 ORDER BY film_name"
    )
    short_films = cursor.fetchall()

    for film in short_films:
        print("Film Name: {}".format(film[0]))
        print("Runtime: {}\n".format(film[1]))

    # Query 4: Display films organized by director.
    print("-- DISPLAYING Director RECORDS in Order --")
    cursor.execute(
        "SELECT film_name, film_director FROM film "
        "ORDER BY film_director, film_name DESC"
    )
    directors = cursor.fetchall()

    for film in directors:
        print("Film Name: {}".format(film[0]))
        print("Director: {}\n".format(film[1]))

except mysql.connector.Error as err:
    print("Database error: {}".format(err))

finally:
    if cursor is not None:
        cursor.close()
    if db is not None and db.is_connected():
        db.close()
