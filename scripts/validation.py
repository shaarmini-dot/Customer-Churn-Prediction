
import pandas as pd

def validate_dataset():

    df = pd.read_csv("data/WA_Fn-UseC_-Telco-Customer-Churn.csv")

    df["TotalCharges"] = pd.to_numeric(
        df["TotalCharges"],
        errors="coerce"
    )

    print("========== DATA VALIDATION ==========")

    print("\nChecking Missing Values")
    print(df.isnull().sum())

    print("\nChecking Duplicate Records")
    print(df.duplicated().sum())

    print("\nChecking Data Types")
    print(df.dtypes)

    print("\nValidation Completed Successfully")

if __name__ == "__main__":
    validate_dataset()
