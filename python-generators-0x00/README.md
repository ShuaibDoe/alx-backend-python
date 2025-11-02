#  Python Generators - Getting Started with Database Streaming

##  About the Task
This project introduces **Python generators** by first establishing a foundation in **data handling** through database setup and seeding.  
You’ll set up a **MySQL database**, create tables, and populate them with data from a CSV file — all using Python scripts.

The database will later serve as a data source for generator functions that **stream data row by row**, supporting efficient memory use.

---

##  Objective
Create a generator-ready data environment by:
1. Connecting to MySQL.
2. Creating a database `ALX_prodev` (if it doesn’t exist).
3. Creating a table `user_data`.
4. Populating the table with data from `user_data.csv`.

---

##  Requirements
- Python 3.x
- MySQL Server running locally
- `mysql-connector-python` library  
  Install it with:
  ```bash
  pip install mysql-connector-python
