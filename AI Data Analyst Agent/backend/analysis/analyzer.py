import pandas as pd

def get_basic_statistics(df):
    """Return basic information about a dataset."""

    return {
        "rows": len(df),
        "columns": len(df.columns),
        "column_names": list(df.columns),
        "numeric_columns": list(
            df.select_dtypes(include="number").columns
        )
    }


def analyze_column(df, column):
    """Calculate statistics for a numeric column."""

    if column not in df.columns:
        raise ValueError(f"Column '{column}' does not exist.")

    if not pd.api.types.is_numeric_dtype(df[column]):
        raise ValueError(f"Column '{column}' is not numeric.")

    return {
        "column": column,
        "sum": df[column].sum(),
        "average": df[column].mean(),
        "minimum": df[column].min(),
        "maximum": df[column].max()
    }


def group_analysis(df, group_column, value_column):
    """Calculate total values for each group."""

    if group_column not in df.columns:
        raise ValueError(f"Column '{group_column}' does not exist.")

    if value_column not in df.columns:
        raise ValueError(f"Column '{value_column}' does not exist.")

    if not pd.api.types.is_numeric_dtype(df[value_column]):
        raise ValueError(f"Column '{value_column}' is not numeric.")

    result = (
        df.groupby(group_column)[value_column]
        .sum()
        .reset_index()
    )

    return result


if __name__ == "__main__":

    # Load dataset
    df = pd.read_csv("data/sales.csv")

    # 1. Basic statistics
    print("\nBASIC STATISTICS:")
    print(get_basic_statistics(df))

    # 2. Column analysis
    print("\nSALES ANALYSIS:")
    print(analyze_column(df, "Sales"))

    # 3. Group analysis
    print("\nTOTAL SALES BY PRODUCT:")
    print(group_analysis(df, "Product", "Sales"))

    print("\nTOTAL SALES BY REGION:")
    print(group_analysis(df, "Region", "Sales"))
