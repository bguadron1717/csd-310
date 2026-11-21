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
#MySQL: movies_queries.py. Connection test code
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

        # Executing my query that displays all the studio records
        print("-- DISPLAYING Studio RECORDS --\n")

        db_cursor.execute("select * from studio")
        studios_record = db_cursor.fetchall()

        for studio in studios_record:
            print("Studio ID: {} \nStudio Name: {}\n".format(studio[0], studio[1]))

        # Executing my query that displays all the genre records
        print("-- DISPLAYING Genre RECORDS --\n")

        db_cursor.execute("select * from genre")
        genres_record = db_cursor.fetchall()

        for genre in genres_record:
            print("Genre ID: {} \nGenre Name: {}\n".format(genre[0], genre[1]))

        # Executing my query that displays the movies with a runtime of less than 2 hours
        print("-- DISPLAYING Short Film RECORDS --\n")

        db_cursor.execute("select film_name, film_runtime from film where film_runtime < 120")
        films_record = db_cursor.fetchall()

        for film in films_record:
            print("Film Name: {} \nRuntime: {}\n".format(film[0], film[1]))

        # Executing my query that displays the films grouped by director
        print("-- DISPLAYING Director RECORDS in Order --\n")

        db_cursor.execute("select film_name, film_director from film order by film_director")
        directors_record = db_cursor.fetchall()

        for director in directors_record:
            print("Film Name: {} \nDirector: {}\n".format(director[0], director[1]))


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