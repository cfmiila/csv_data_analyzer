
import pandas as pd


def load_csv(file_path):
    try:
        df = pd.read_csv(file_path)

        
        df.columns = (
            df.columns
            .str.strip()
            .str.lower()
            .str.replace(" ", "_")
        )

        return df

    except FileNotFoundError:
        print(" File not found.")
        return None


def basic_info(df):
    print("\n BASIC INFORMATION")
    print(f"Total rows: {len(df)}")
    print(f"Columns: {list(df.columns)}")


def numeric_analysis(df, column):
    if column not in df.columns:
        print(" Column not found.")
        return

    if not pd.api.types.is_numeric_dtype(df[column]):
        print(" Column is not numeric.")
        return

    print(f"\n📊 NUMERIC ANALYSIS: {column}")
    print(f"Mean: {df[column].mean():.2f}")
    print(f"Min: {df[column].min()}")
    print(f"Max: {df[column].max()}")


def categorical_analysis(df, column):
    if column not in df.columns:
        print(" Column not found.")
        return

    print(f"\n📊 CATEGORICAL ANALYSIS: {column}")
    print(df[column].value_counts())


def export_report(df, filename="report.csv"):
    summary = df.describe(include="all")
    summary.to_csv(filename)
    print(f"\n Report exported to {filename}")


def main():
    print("📊 CSV DATA ANALYZER")

    df = load_csv("data_test.csv")

    if df is None:
        return

    basic_info(df)

    print("\nAvailable columns:")
    for col in df.columns:
        print("-", col)

    column = input("\nType a column name to analyze: ")

    numeric_analysis(df, column)
    categorical_analysis(df, column)

    export_report(df)


if __name__ == "__main__":
    main()
