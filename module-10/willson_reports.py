# Name: Mollee Beck, Brian Guadron, Jarred Jones, Leon Truong, Joshua Xiong
# Date: 12/10/2026
# Assignment Number - Module 10.1 Milestone #3

# Willson Financial business reports


import mysql.connector
from mysql.connector import errorcode

config = {
    "user": "willson_user",
    "password": "finance123",
    "host": "127.0.0.1",
    "database": "willson_financial_db",
    "raise_on_warnings": True,
}

# Report 1: clients added in each of the six full months before this month.
# The month list makes sure months with no new clients still show as 0.
NEW_CLIENTS = """
WITH RECURSIVE months AS (
    SELECT CAST(DATE_FORMAT(CURDATE() - INTERVAL 6 MONTH, '%Y-%m-01') AS DATE)
           AS month_start
    UNION ALL
    SELECT month_start + INTERVAL 1 MONTH
    FROM months
    WHERE month_start + INTERVAL 1 MONTH
          < CAST(DATE_FORMAT(CURDATE(), '%Y-%m-01') AS DATE)
)
SELECT DATE_FORMAT(m.month_start, '%M %Y'), COUNT(c.client_id)
FROM months m
LEFT JOIN clients c
    ON c.date_created >= m.month_start
   AND c.date_created < m.month_start + INTERVAL 1 MONTH
GROUP BY m.month_start
ORDER BY m.month_start
"""

# Report 2: total assets per client (clients with no assets count as $0).
CLIENT_ASSETS = """
SELECT CONCAT(c.first_name, ' ', c.last_name),
       COALESCE(SUM(a.asset_value), 0) AS total_assets
FROM clients c
LEFT JOIN assets a ON a.client_id = c.client_id
GROUP BY c.client_id, c.first_name, c.last_name
ORDER BY total_assets DESC
"""

# Report 3: clients with more than 10 transactions in one month,
# counting all of the client's accounts together.
HIGH_ACTIVITY = """
SELECT CONCAT(c.first_name, ' ', c.last_name),
       DATE_FORMAT(t.transaction_date, '%Y-%m') AS month,
       COUNT(*) AS transaction_count
FROM clients c
JOIN accounts a ON a.client_id = c.client_id
JOIN transactions t ON t.account_id = a.account_id
GROUP BY c.client_id, c.first_name, c.last_name, month
HAVING COUNT(*) > 10
ORDER BY month, transaction_count DESC
"""


def heading(title):
    print("\n" + "=" * 56)
    print(title)
    print("=" * 56)


def new_clients_report(cursor):
    heading("REPORT 1: New Clients per Month (Past Six Months)")
    cursor.execute(NEW_CLIENTS)
    rows = cursor.fetchall()
    print(f"{'Month':<25}{'New Clients':>12}")
    for month, count in rows:
        print(f"{month:<25}{count:>12}")
    print(f"{'Total':<25}{sum(r[1] for r in rows):>12}")


def average_assets_report(cursor):
    heading("REPORT 2: Client Assets and Average")
    cursor.execute(CLIENT_ASSETS)
    rows = cursor.fetchall()
    print(f"{'Client':<25}{'Total Assets':>16}")
    for name, total in rows:
        print(f"{name:<25}{'$' + format(total, ',.2f'):>16}")
    if rows:
        average = sum(r[1] for r in rows) / len(rows)
        print("-" * 41)
        print(f"{'Average per client':<25}{'$' + format(average, ',.2f'):>16}")


def high_activity_report(cursor):
    heading("REPORT 3: Clients with More Than 10 Transactions a Month")
    cursor.execute(HIGH_ACTIVITY)
    rows = cursor.fetchall()
    print(f"{'Client':<25}{'Month':<12}{'Transactions':>12}")
    for name, month, count in rows:
        print(f"{name:<25}{month:<12}{count:>12}")
    print(f"\nNumber of high-activity clients: {len({r[0] for r in rows})}")


def main():
    try:
        db = mysql.connector.connect(**config)
    except mysql.connector.Error as err:
        if err.errno == errorcode.ER_ACCESS_DENIED_ERROR:
            print("The username or password is invalid.")
        elif err.errno == errorcode.ER_BAD_DB_ERROR:
            print("The database does not exist.")
        else:
            print(err)
        return

    cursor = db.cursor()
    new_clients_report(cursor)
    average_assets_report(cursor)
    high_activity_report(cursor)
    cursor.close()
    db.close()


if __name__ == "__main__":
    main()
