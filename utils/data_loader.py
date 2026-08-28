import pandas as pd
from pathlib import Path


class DataLoader:

    @staticmethod
    def load_file(file_path: str):

        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(
                f"Dataset not found: {file_path}"
            )

        if path.suffix == ".csv":
            df = pd.read_csv(path)

        elif path.suffix in [".xlsx", ".xls"]:
            df = pd.read_excel(path)

        else:
            raise ValueError(
                "Only CSV and Excel files are supported."
            )

        return df