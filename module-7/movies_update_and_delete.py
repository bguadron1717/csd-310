# Name: Brian Guadron
# Date: 11/28/2026
# Assignment Number - Module 7.2 Assignment - Movies: Update & Deletes
#
# Purpose - The purpose is to develop a Python program that connects to MySQL movies database. The program inserts a new movie, updates a movie
# and deletes a movie from the database. Then it displays the records
# program.
#
# Resource: I used the book - MySQL Explained - Chapter 9 and Sams Teach Yourself SQL in 10 Minutes - Lesson 12, 13, 16, Appendix B,
# and Appendix D to complete the assignment.
#



""" import statements """
import mysql.connector  # to connect
from mysql.connector import errorcode

import dotenv  # to use .env file
from dotenv import dotenv_values

# using our .env file
secrets = dotenv_values(".env")

""" database config object """
config = {
    "user": secrets["USER"],
    "password": secrets["PASSWORD"],
    "host": secrets["HOST"],
    "database": secrets["DATABASE"],
    "raise_on_warnings": True  # not in .env file
}

db = None


def show_films(cursor, title):
   # Method to execute an inner join on all tables,
   # iterate over the dataset and output the results to the terminal window.

   cursor.execute("Select film_name as Name, film_director as Director, genre_name as Genre, studio_name as Studio from film INNER JOIN genre on film.genre_id = genre.genre_id INNER JOIN studio on film.studio_id = studio.studio_id")

   # Get the results from the cursor object
   films = cursor.fetchall()

   # Display the output label
   print("\n-- {} --".format(title))

   # Iterate over the film data set and display the results
   for film in films:
       print("Film Name: {}\nDirector: {}\nGenre Name: {}\nStudio Name: {}\n".format(film[0], film[1], film[2], film[3]))


#MySQL: movies_update_and_delete.py. Connection test code
try:
    """ try/catch block for handling potential MySQL database errors """
    db = mysql.connector.connect(**config)  # connect to the movies database

    # Checking if the connection to the database is available
    if db.is_connected():
        # output the connection status
        print("\nDatabase user {} connected to MySQL on host {} with database {}\n".format(
            config["user"],
            config["host"],
            config["database"]
        ))

        # Created the db cursor to be able to process my queries
        db_cursor = db.cursor()

        # Displaying the films before making any changes
        show_films(db_cursor, "DISPLAYING FILMS")

        # Inserting the departed movie into my database
        db_cursor.execute("Insert into film(film_name, film_director, film_runtime, film_releaseDate, genre_id, studio_id) values ('The Departed', 'Martin Scorsese', 151, 2006, 3, 3)")
        db.commit()

        # Displaying the films after inserting The Departed movie
        show_films(db_cursor, "DISPLAYING FILMS AFTER INSERT")

        # Updating the genre id to Horror for the Alien movie
        db_cursor.execute("Update film set genre_id = 1 where film_name = 'Alien'")
        db.commit()

        # Displaying the films after updating Alien to Horror for the genre id
        show_films(db_cursor, "DISPLAYING FILMS AFTER UPDATE - Changed Alien to Horror")

        # Deleting the Gladiator movie from the database
        db_cursor.execute("Delete from film where film_name = 'Gladiator'")
        db.commit()

        # Displaying the films after deleting the gladiator movie from the database
        show_films(db_cursor, "DISPLAYING FILMS AFTER DELETE")

        # Closing the cursor
        db_cursor.close()


except mysql.connector.Error as err:
    """ on error code """

    if err.errno == errorcode.ER_ACCESS_DENIED_ERROR:
        print("  The supplied username or password are invalid")

    elif err.errno == errorcode.ER_BAD_DB_ERROR:
        print("  The specified database does not exist")

    else:
        print(err)

finally:
    """ close the connection to MySQL """
    if db is not None:
        db.close()