import pandas as pd
import os
def load_iris(path):
    df = pd.read_csv(path)
    return df

def basic_analytics(df):
    print(df.head(10))
    print(f"Shape: {df.shape}")
    print(f"Columns: {list(df.columns)}")
    print(df.describe())

def save_by_species(df, folder):
    species_paths = []
    for species, group in df.groupby("species"):
        new_folder = os.path.join(folder, f'{species}.csv')
        group.to_csv(new_folder)
        species_paths.append(new_folder)
    return species_paths
