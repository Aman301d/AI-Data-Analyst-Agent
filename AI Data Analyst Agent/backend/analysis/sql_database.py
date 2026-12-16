
import sqlite3
from pathlib import Path

from backend.analysis.dataset_manager import get_active_dataset


# Define the database location
DATABASE_PATH = (
    Path(__file__).resolve().parents[2]
    / "data"
    / "sales.db"
)


def refresh_database():
    """
    Refresh the SQLite sales table using the active dataset.
    """

    df = get_active_dataset()

    connection = sqlite3.connect(DATABASE_PATH)

    try:
        df.to_sql(
            "sales",
            connection,
            if_exists="replace",
            index=False
        )

        connection.commit()

    finally:
        connection.close()


if __name__ == "__main__":

    refresh_database()

    print("SQLite database refreshed successfully!")
