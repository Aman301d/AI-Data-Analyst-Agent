
import pandas as pd
from pathlib import Path


# Project's default dataset
DEFAULT_DATASET_PATH = (
    Path(__file__).resolve().parents[2]
    / "data"
    / "sales.csv"
)


# Currently active dataset
active_dataset = pd.read_csv(DEFAULT_DATASET_PATH)
active_dataset_name = "sales.csv"


def set_active_dataset(df: pd.DataFrame, filename: str):
    """
    Set a new dataset as the currently active dataset.
    """
    global active_dataset, active_dataset_name

    active_dataset = df.copy()
    active_dataset_name = filename


def get_active_dataset() -> pd.DataFrame:
    """
    Return the currently active dataset.
    """
    return active_dataset.copy()


def get_active_dataset_name() -> str:
    """
    Return the name of the currently active dataset.
    """
    return active_dataset_name
