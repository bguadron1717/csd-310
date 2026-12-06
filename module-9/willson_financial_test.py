# Name: Mollee Beck, Brian Guadron, Jarred Jones, Leon Truong, Joshua Xiong
# Date: 12/04/2026
# Assignment Number - Module 9.1 Milestone #2
#
# Purpose - The purpose is to develop a Python program that connects to the Willson Financial database and displays the records stored in each table - clients
# accounts, assets, and transactions.
#
# Resource: We used the module 5 and movies_update_and_delete to complete the homework.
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


def show_clients(cursor, title):
   # Method that uses the select statement to displays all records from the client table
   cursor.execute("Select client_id, first_name, last_name, email, phone_number, address, dob, ssn, date_created from clients;")

   # Get the results from the cursor object
   clients = cursor.fetchall()

   # Display the output label
   print("\n-- {} --".format(title))

   # Iterate over the client data set and display the results
   for client in clients:
       print("Client ID: {}\nFirst Name: {}\nLast Name: {}\nEmail: {}\nPhone Number: {}\nAddress: {}\nDOB: {}\nSSN: {}\nDate Created: {}\n".format(
           client[0], client[1], client[2], client[3], client[4], client[5], client[6], client[7], client[8]))

def show_assets(cursor, title):
   # Method that uses the select statement to displays all records from the asset table
   cursor.execute("Select client_id, asset_type, asset_value From assets;")

   # Get the results from the cursor object
   assets = cursor.fetchall()

   # Display the output label
   print("\n-- {} --".format(title))

   # Iterate over the asset data set and display the results
   for asset in assets:
       print("Client ID: {}\nAsset Type: {}\nAsset Value: {}\n ".format(asset[0], asset[1], asset[2]))


def show_accounts(cursor, title):
    # Method that uses the select statement to displays all records from the account table
    cursor.execute("Select client_id, account_number, account_type, date_created From accounts;")

    # Get the results from the cursor object
    accounts = cursor.fetchall()

    # Display the output label
    print("\n-- {} --".format(title))

    # Iterate over the accounts data set and display the results
    for account in accounts:
        print(
            "Client ID: {}\nAccount Number: {}\nAccount Type: {}\nDate Created: {}\n".format(account[0], account[1],
                                                                                                account[2], account[3]))


def show_transactions(cursor, title):
    # Method that uses the select statement to displays all records from the transaction table
    cursor.execute("SELECT account_id, transaction_date, transaction_type, transaction_amount FROM transactions;")

    # Get the results from the cursor object
    transactions = cursor.fetchall()

    # Display the output label
    print("\n-- {} --".format(title))

    # Iterate over the transaction data set and display the results
    for transaction in transactions:
        print("Account ID: {}\nTransaction Date: {}\nTransaction Type: {}\nTransaction Amount: ${:.2f}\n".format(
            transaction[0],
            transaction[1],
            transaction[2],
            transaction[3]
        ))


#MySQL: willson_financial_test.py. Connection test code
try:
    """ try/catch block for handling potential MySQL database errors """
    db = mysql.connector.connect(**config)  # connect to the willson_financial_db database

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

        # Displaying the clients, accounts, assets, and transactions before making any changes
        show_clients(db_cursor, "DISPLAYING CLIENTS")
        show_accounts(db_cursor, "DISPLAYING ACCOUNTS")
        show_assets(db_cursor, "DISPLAYING ASSETS")
        show_transactions(db_cursor, "DISPLAYING TRANSACTIONS")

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