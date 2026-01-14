import pandas as pd 


def load_csv(file_path):
    try:
        df = pd.read_csv(file_path)

        
        df.columns=(
            df.columns
            .str.strip()
            .str.lower()
            .str.replace(",""-")
        )
        
        
        return df
    except FileNotFoundError:
        print("File not found.")
        return None
    
    
    def basic_info(df):
        print("\nBASIC INFORMATION")
        print(f"Total rows:{len(df)}")
        
        def numeric_analysis9(df,column):
            if column not in df.columns:
                print("Column not found.")
                return
            
            
            if not pd.api.types.is_numeric_dtype(df[column]):
                print("Column is not numeric.")
                return
            
            print(f"\n NUMERIC ANALYSIS:{column}")
            print(f"Mean:{df[column].mean():.2f}")
            print(f"Min: {df[column].min()}")
            print(f"Max: {df[column].max()}")
