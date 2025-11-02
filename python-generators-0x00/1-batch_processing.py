#!/usr/bin/python3
"""
1-batch_processing.py
Project: ALX Backend Python - Generators
Author: Shuaib Doe

Description:
    This module defines two generator-based functions to stream and process
    user data from the MySQL database `ALX_prodev` in batches.
"""

import mysql.connector
from mysql.connector import Error


def stream_users_in_batches(batch_size=50):
    """
    Generator function that fetches rows from the user_data table in batches.

    Args:
        batch_size (int): Number of rows to fetch per batch.

    Yields:
        list: A batch (list) of user dictionaries.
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

            while True:
                batch = cursor.fetchmany(batch_size)
                if not batch:
                    break
                yield batch  

    except Error as e:
        print(f"Error fetching batches: {e}")
    finally:
        if cursor:
            cursor.close()
        if connection and connection.is_connected():
            connection.close()


def batch_processing(batch_size=50):
    """
    Processes batches of users and filters those over the age of 25.

    Args:
        batch_size (int): Number of rows to fetch per batch.
    """
    for batch in stream_users_in_batches(batch_size):
        # Filter users over 25 in the current batch
        processed_batch = (user for user in batch if user['age'] > 25)
        for user in processed_batch:
            print(user)
