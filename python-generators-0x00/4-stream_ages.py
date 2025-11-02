#!/usr/bin/python3
"""
4-stream_ages.py
Project: ALX Backend Python - Generators
Author: Shuaib Doe

Description:
    Efficiently compute the average age of users using Python generators
    to avoid loading the entire dataset into memory.
"""

import seed


def stream_user_ages():
    """
    Generator function that yields user ages one by one.

    Yields:
        int: The age of each user.
    """
    connection = seed.connect_to_prodev()
    cursor = connection.cursor(dictionary=True)
    cursor.execute("SELECT age FROM user_data")

    for row in cursor:
        yield row["age"]

    connection.close()


def average_age():
    """
    Calculates and prints the average age of all users
    using a memory-efficient generator.

    Returns:
        float: The computed average age.
    """
    total_age = 0
    count = 0

    for age in stream_user_ages():
        total_age += age
        count += 1

    average = total_age / count if count > 0 else 0
    print(f"Average age of users: {average:.2f}")
    return average


if __name__ == "__main__":
    average_age()
