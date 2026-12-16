
from langchain_core.tools import tool

from backend.analysis.dataset_manager import get_active_dataset


@tool
def get_dataset_overview() -> str:
    """Get an overview of the currently active dataset, including
    its rows, columns, column names, data types and missing values."""

    df = get_active_dataset()

    overview = {
        "Total rows": len(df),
        "Total columns": len(df.columns),
        "Column names": df.columns.tolist(),
        "Data types": df.dtypes.astype(str).to_dict(),
        "Missing values": df.isnull().sum().to_dict()
    }

    return str(overview)


@tool
def get_column_statistics(column_name: str) -> str:
    """Calculate statistics for any numeric column in the dataset.
    Provide the exact column name."""

    df = get_active_dataset()

    if column_name not in df.columns:
        return f"Column '{column_name}' does not exist. Available columns: {df.columns.tolist()}"

    if not __import__("pandas").api.types.is_numeric_dtype(df[column_name]):
        return f"Column '{column_name}' is not numeric."

    result = df[column_name].describe()

    return result.to_string()


@tool
def get_grouped_analysis(
    group_column: str,
    value_column: str,
    aggregation: str = "sum"
) -> str:
    """Group data by one column and calculate sum, average or count
    for another column. Provide exact column names.
    Aggregation must be sum, mean or count."""

    df = get_active_dataset()

    if group_column not in df.columns:
        return f"Column '{group_column}' does not exist."

    if value_column not in df.columns:
        return f"Column '{value_column}' does not exist."

    aggregation = aggregation.lower()

    if aggregation not in ["sum", "mean", "count"]:
        return "Invalid aggregation. Use sum, mean or count."

    if aggregation in ["sum", "mean"]:
        if not df[value_column].dtype.kind in "iuf":
            return f"Column '{value_column}' must be numeric for {aggregation}."

    grouped = df.groupby(group_column)[value_column]

    if aggregation == "sum":
        result = grouped.sum()
    elif aggregation == "mean":
        result = grouped.mean()
    else:
        result = grouped.count()

    return result.sort_values(ascending=False).to_string()


@tool
def search_dataset(column_name: str, search_value: str) -> str:
    """Search for rows containing a particular value in any dataset
    column. Provide the exact column name and search value."""

    df = get_active_dataset()

    if column_name not in df.columns:
        return f"Column '{column_name}' does not exist."

    matches = df[
        df[column_name].astype(str).str.contains(
            search_value,
            case=False,
            na=False,
            regex=False
        )
    ]

    if matches.empty:
        return "No matching records found."

    return matches.head(20).to_string(index=False)


# List of available tools
tools = [
    get_dataset_overview,
    get_column_statistics,
    get_grouped_analysis,
    search_dataset
]


if __name__ == "__main__":

    print("\nDATASET OVERVIEW:")
    print(get_dataset_overview.invoke({}))

    print("\nCOLUMN STATISTICS:")
    print(
        get_column_statistics.invoke({
            "column_name": "Sales"
        })
    )

    print("\nGROUPED ANALYSIS:")
    print(
        get_grouped_analysis.invoke({
            "group_column": "Product",
            "value_column": "Sales",
            "aggregation": "sum"
        })
    )

    print("\nSEARCH DATASET:")
    print(
        search_dataset.invoke({
            "column_name": "Product",
            "search_value": "Laptop"
        })
    )
