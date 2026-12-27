import mysql.connector
from mysql.connector import Error

from config import HOST, PORT, DATABASE, ACCOUNTS


def get_connection(account):
    conn = mysql.connector.connect(
        host=HOST,
        port=PORT,
        database=DATABASE,
        user=ACCOUNTS[account]["user"],
        password=ACCOUNTS[account]["password"],
    )
    return conn


def run_select(account, query, params=()):
    conn = get_connection(account)
    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute(query, params)
        return cursor.fetchall()
    finally:
        cursor.close()
        conn.close()


def run_write(account, query, params=(), user_id=None):
    conn = get_connection(account)
    cursor = conn.cursor()
    try:
        cursor.execute("SET @app_user_id = %s", (user_id,))
        cursor.execute(query, params)
        conn.commit()
        return cursor.rowcount
    except Error:
        conn.rollback()
        raise
    finally:
        cursor.close()
        conn.close()


def run_transaction(account, steps, user_id=None):
    conn = get_connection(account)
    cursor = conn.cursor()
    try:
        cursor.execute("SET @app_user_id = %s", (user_id,))
        for query, params in steps:
            cursor.execute(query, params)
        conn.commit()
    except Error:
        conn.rollback()
        raise
    finally:
        cursor.close()
        conn.close()


def run_procedure(account, name, params=(), user_id=None):
    conn = get_connection(account)
    cursor = conn.cursor()
    try:
        cursor.execute("SET @app_user_id = %s", (user_id,))
        cursor.callproc(name, params)
        rows = []
        for result in cursor.stored_results():
            columns = result.column_names
            for row in result.fetchall():
                rows.append(dict(zip(columns, row)))
        conn.commit()
        return rows
    except Error:
        conn.rollback()
        raise
    finally:
        cursor.close()
        conn.close()


def error_message(error):
    messages = {
        1044: "Your account does not have the permission for this operation.",
        1045: "The database refused the username or the password.",
        1048: "A required field is empty.",
        1062: "This value already exists, it must be unique.",
        1142: "Your account does not have the permission for this operation.",
        1143: "Your account does not have the permission for this operation.",
        1264: "The number is out of the accepted range.",
        1370: "Your account does not have the permission for this operation.",
        1406: "The text is too long for this field.",
        1451: "Impossible to delete: other records still use this one.",
        1452: "The selected record does not exist.",
        2003: "MySQL is not running. Start the server and try again.",
    }
    if error.errno == 1644:
        return error.msg
    if error.errno == 3819:
        return check_message(error.msg)
    return messages.get(error.errno, f"Database error {error.errno}: {error.msg}")


def check_message(text):
    checks = {
        "CHCK_price": "The price must be greater than 0 and at most 100000.",
        "CHCK_sku": "The SKU must have exactly 8 characters, for example SOF-0001.",
        "CHCK_quantity": "The quantity must be between 0 and 10000.",
        "CHCK_min_quantity": "The minimum quantity cannot be negative.",
        "CHCK_item_quantity": "The quantity must be greater than 0.",
        "CHCK_customer_phone": "The phone number must have exactly 8 digits.",
        "CHCK_showroom_phone": "The phone number must have exactly 8 digits.",
        "CHCK_customer_email": "The email is not valid.",
        "CHCK_showroom_email": "The email is not valid.",
        "CHCK_user_email": "The email is not valid.",
        "CHCK_visit": "A visit needs a visit date.",
        "CHCK_dimensions": "The dimensions must be greater than 0.",
        "CHCK_launch_year": "The launch year must be between 2000 and 2100.",
    }
    for name, message in checks.items():
        if f"'{name}'" in text:
            return message
    return "The database refused this value."
