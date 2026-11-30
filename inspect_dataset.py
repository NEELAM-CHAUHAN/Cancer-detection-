
import pandas as pd
import os

# Dataset folder
DATA_DIR = "data"

# CSV files
files = [
    "mass_case_description_train_set.csv",
    "mass_case_description_test_set.csv",
    "calc_case_description_train_set.csv",
    "calc_case_description_test_set.csv"
]

# Inspect each CSV file
for file in files:
    file_path = os.path.join(DATA_DIR, file)

    print("\n" + "=" * 60)
    print("FILE:", file)

    if os.path.exists(file_path):
        df = pd.read_csv(file_path)

        print("Total Records:", len(df))
        print("Total Columns:", len(df.columns))

        print("\nColumn Names:")
        print(df.columns.tolist())

        print("\nFirst 5 Records:")
        print(df.head())
    else:
        print("FILE NOT FOUND:", file)
