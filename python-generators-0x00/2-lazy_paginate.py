#!/usr/bin/python3
"""
2-lazy_paginate.py
Project: ALX Backend Python - Generators
Author: Shuaib Doe

Description:
    Implements lazy pagination using Python generators to fetch paginated
    user data from the MySQL database 'ALX_prodev' only when needed.
"""

import seed


def paginate_users(page_size, offset):
    """
    Fetches a page of users from the user_data table.

    Args:
        page_size (int): Number of rows to fetch per page.
        offset (int): Number of rows to skip before starting to fetch.

    Returns:
        list: A list of user dictionaries for the current page.
    """
    connection = seed.connect_to_prodev()
    cursor = connection.cursor(dictionary=True)
    cursor.execute(f"SELECT * FROM user_data LIMIT {page_size} OFFSET {offset}")
    rows = cursor.fetchall()
    connection.close()
    return rows


def lazy_pagination(page_size):
    """
    Generator function that lazily loads pages from the user_data table.

    Args:
        page_size (int): Number of rows per page.

    Yields:
        list: A list of users for the current page.
    """
    offset = 0
    while True:
        page = paginate_users(page_size, offset)
        if not page:
            break
        yield page
        offset += page_size
