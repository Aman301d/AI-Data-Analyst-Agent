
from langchain_core.tools import tool

from backend.analysis.sql_analyzer import execute_query


def get_table_columns():
    """Get column names and data types from the active SQL table."""

    result = execute_query("PRAGMA table_info(sales)")

    return {
        row[1]: row[2]
        for row in result
    }


def quote_identifier(name):
    """Safely quote a SQL column identifier."""

    return '"' + name.replace('"', '""') + '"'


@tool
def sql_dataset_overview() -> str:
    """Get the number of rows, columns, names and data types
    of the currently active dataset using SQLite."""

    columns = get_table_columns()

    result = execute_query("SELECT COUNT(*) FROM sales")

    total_rows = result[0][0]

    return str({
        "Total rows": total_rows,
        "Total columns": len(columns),
        "Columns and data types": columns
    })


@tool
def sql_column_analysis(
    column_name: str,
    aggregation: str = "sum"
) -> str:
    """Calculate sum, average, minimum, maximum or count
    for a specified dataset column using SQLite."""

    columns = get_table_columns()

    if column_name not in columns:
        return f"Column not found. Available columns: {list(columns.keys())}"

    aggregation = aggregation.lower()

    allowed_aggregations = [
        "sum", "avg", "min", "max", "count"
    ]

    if aggregation not in allowed_aggregations:
        return "Use sum, avg, min, max or count."

    if aggregation in ["sum", "avg"]:
        numeric_types = (
            "INT", "REAL", "FLOAT", "DOUBLE",
            "NUMERIC", "DECIMAL"
        )

        if not any(
            data_type.upper().startswith(t)
            for t in numeric_types
            for data_type in [columns[column_name]]
        ):
            return f"Column '{column_name}' is not numeric."

    safe_column = quote_identifier(column_name)

    query = f"""
    SELECT {aggregation.upper()}({safe_column})
    FROM sales
    """

    result = execute_query(query)

    return f"{aggregation.upper()} of {column_name}: {result[0][0]}"


@tool
def sql_grouped_analysis(
    group_column: str,
    value_column: str,
    aggregation: str = "sum"
) -> str:
    """Group the dataset by one column and calculate sum,
    average or count for another column using SQLite."""

    columns = get_table_columns()

    if group_column not in columns:
        return f"Column '{group_column}' does not exist."

    if value_column not in columns:
        return f"Column '{value_column}' does not exist."

    aggregation = aggregation.lower()

    if aggregation not in ["sum", "avg", "count"]:
        return "Use sum, avg or count."

    if aggregation in ["sum", "avg"]:
        numeric_types = (
            "INT", "REAL", "FLOAT", "DOUBLE",
            "NUMERIC", "DECIMAL"
        )

        if not any(
            columns[value_column].upper().startswith(t)
            for t in numeric_types
        ):
            return f"Column '{value_column}' is not numeric."

    safe_group = quote_identifier(group_column)
    safe_value = quote_identifier(value_column)

    query = f"""
    SELECT
        {safe_group},
        {aggregation.upper()}({safe_value}) AS result
    FROM sales
    GROUP BY {safe_group}
    ORDER BY result DESC
    """

    result = execute_query(query)

    return str(result)


@tool
def sql_search_dataset(
    column_name: str,
    search_value: str
) -> str:
    """Search for a specific value inside any column
    of the active dataset using SQLite."""

    columns = get_table_columns()

    if column_name not in columns:
        return f"Column '{column_name}' does not exist."

    safe_column = quote_identifier(column_name)

    query = f"""
    SELECT *
    FROM sales
    WHERE CAST({safe_column} AS TEXT) LIKE ?
    LIMIT 20
    """

    result = execute_query(
        query,
        (f"%{search_value}%",)
    )

    if not result:
        return "No matching records found."

    return str(result)


# Available SQL tools
sql_tools = [
    sql_dataset_overview,
    sql_column_analysis,
    sql_grouped_analysis,
    sql_search_dataset
]
