
import sqlite3

from backend.analysis.sql_database import (
    DATABASE_PATH,
    refresh_database
)


def execute_query(query, parameters=()):
    """Execute a SQL query and return all results."""

    # Refresh SQLite using the active dataset
    refresh_database()

    connection = sqlite3.connect(DATABASE_PATH)

    try:
        cursor = connection.cursor()

        cursor.execute(query, parameters)

        results = cursor.fetchall()

        return results

    finally:
        connection.close()


def get_total_sales():
    """Calculate total sales."""

    query = "SELECT SUM(Sales) FROM sales"

    result = execute_query(query)

    return result[0][0]


def get_total_profit():
    """Calculate total profit."""

    query = "SELECT SUM(Profit) FROM sales"

    result = execute_query(query)

    return result[0][0]


def get_sales_by_region():
    """Calculate sales grouped by region."""

    query = """
    SELECT Region, SUM(Sales)
    FROM sales
    GROUP BY Region
    ORDER BY SUM(Sales) DESC
    """

    return execute_query(query)


def get_top_products():
    """Find products ranked by total sales."""

    query = """
    SELECT Product, SUM(Sales) AS Total_Sales
    FROM sales
    GROUP BY Product
    ORDER BY Total_Sales DESC
    """

    return execute_query(query)


def get_average_sales():
    """Calculate average sales per order."""

    query = "SELECT AVG(Sales) FROM sales"

    result = execute_query(query)

    return result[0][0]


if __name__ == "__main__":

    print("\nTOTAL SALES:")
    print(get_total_sales())

    print("\nTOTAL PROFIT:")
    print(get_total_profit())

    print("\nSALES BY REGION:")
    print(get_sales_by_region())

    print("\nPRODUCT RANKING:")
    print(get_top_products())

    print("\nAVERAGE SALES:")
    print(get_average_sales())
