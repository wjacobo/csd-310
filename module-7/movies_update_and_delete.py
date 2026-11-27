
"""Module 7.2 - Movies: Update & Deletes"""

from pathlib import Path
import mysql.connector
from dotenv import dotenv_values

# Read database credentials from Module 5.
env_file = Path(__file__).resolve().parent.parent / "module-5" / ".env"
secrets = dotenv_values(env_file)

config = {
    "user": secrets["USER"],
    "password": secrets["PASSWORD"],
    "host": secrets["HOST"],
    "database": secrets["DATABASE"]
}


def show_films(cursor, title):
    """Display film details with studio and genre names."""
    cursor.execute("""
        SELECT
            film.film_name AS Name,
            film.film_director AS Director,
            genre.genre_name AS Genre,
            studio.studio_name AS Studio
        FROM film
        INNER JOIN genre ON film.genre_id = genre.genre_id
        INNER JOIN studio ON film.studio_id = studio.studio_id
        ORDER BY film.film_id
    """)

    films = cursor.fetchall()

    print("\n-- {} --".format(title))
    for film in films:
        print("Name: {}".format(film[0]))
        print("Director: {}".format(film[1]))
        print("Genre: {}".format(film[2]))
        print("Studio: {}\n".format(film[3]))


db = None
cursor = None

try:
    db = mysql.connector.connect(**config)
    cursor = db.cursor()

    # Display original movie records.
    show_films(cursor, "DISPLAYING FILMS")

    # Insert a new movie.
    cursor.execute("""
        INSERT INTO film
            (film_name, film_releaseDate, film_runtime,
             film_director, studio_id, genre_id)
        VALUES
            (%s, %s, %s, %s,
             (SELECT studio_id FROM studio WHERE studio_name = %s),
             (SELECT genre_id FROM genre WHERE genre_name = %s))
    """, (
        "The Invisible Man", "2020", 124,
        "Leigh Whannell", "Blumhouse Productions", "Horror"
    ))
    db.commit()

    show_films(cursor, "DISPLAYING FILMS AFTER INSERT")

    # Update Alien to the Horror genre.
    cursor.execute("""
        UPDATE film
        SET genre_id = (
            SELECT genre_id FROM genre WHERE genre_name = %s
        )
        WHERE film_name = %s
    """, ("Horror", "Alien"))
    db.commit()

    show_films(cursor, "DISPLAYING FILMS AFTER UPDATE")

    # Delete Gladiator.
    cursor.execute(
        "DELETE FROM film WHERE film_name = %s",
        ("Gladiator",)
    )
    db.commit()

    show_films(cursor, "DISPLAYING FILMS AFTER DELETE")

except mysql.connector.Error as err:
    if db is not None:
        db.rollback()
    print("Database error: {}".format(err))

finally:
    if cursor is not None:
        cursor.close()
    if db is not None and db.is_connected():
        db.close()
