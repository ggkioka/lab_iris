import pandas as pd

def load_iris(path):
    df = pd.read_csv(path)
    return df

def basic_analytics(df):
    print(df.head(10))
    print(f"Shape: {df.shape}")
    print(f"Columns: {list(df.columns)}")
    print(df.describe())