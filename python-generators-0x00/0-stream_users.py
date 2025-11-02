#!/usr/bin/python3
"""
0-stream_users.py
Project: ALX Backend Python - Generators
Author: Shuaib Doe

Description:
    A Python generator that streams rows from the MySQL table `user_data`
    one by one, yielding each row as a dictionary.
"""

import mysql.connector
from mysql.connector import Error


def stream_users():
    """
    Generator function that streams users one by one from the `user_data` table.

    Yields:
        dict: A dictionary representing each user row
            e.g. {'user_id': '...', 'name': '...', 'email': '...', 'age': ...}
    """
    connection = None
    cursor = None
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="Doeshuaib77",  
            database="ALX_prodev"
        )

        if connection.is_connected():
            cursor = connection.cursor(dictionary=True)
            cursor.execute("SELECT user_id, name, email, age FROM user_data;")

            for row in cursor:
                yield row

    except Error as e:
        print(f"Error streaming users: {e}")
    finally:
        if cursor:
            cursor.close()
        if connection and connection.is_connected():
            connection.close()
