import pandas as pd
import os
from iristools import stats

def load_iris(path):
    """ function used to load the csv and create two new columns: petal area and petal size"""
    df = pd.read_csv(path)
    df["petal_area"] = df["petal_length"] * df["petal_width"]
    sizes = []
    for length in df["petal_length"]:
        sizes.append(stats.petal_size(length))
    df["petal_size"] = sizes
    # or simpler we can use the apply function: df["petal_size"] = df["petal_length"].apply(petal_size)
    return df

def basic_analytics(df):
    """ function to perform basic analytics"""
    print(df.head(10))
    print(f"Shape: {df.shape}")
    print(f"Columns: {list(df.columns)}")
    print(df.describe())
    print(df["species"].value_counts())    # how many flowers per species
    print(df["species"].unique())          # the unique species
    print(df.sort_values("petal_length", ascending=False).head(5))  # the 5 longest petals
    print(df.isna().sum())                 # how many values are missing per column

    print(df.iloc[0:3])                    # select rows 0, 1, 2
    print(df.loc[df["species"] == "setosa"].head(3))    # select only "setosa" rows
    ## Feel free to try other ways of using loc and iloc.
    # For more information see here:
    # - https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.iloc.html
    # - https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.loc.html

    print(df["species"].head(3))                        # select one column
    print(df[["species", "petal_length"]].head(3))      # select two columns

    numeric = ["sepal_length", "sepal_width", "petal_length", "petal_width"]
    print(f"Sum: {df["petal_length"].sum()}")
    print("Mean:", df["petal_length"].mean())
    print("Min:", df["petal_length"].min(), "Max:", df["petal_length"].max())
    print("Count:", df["petal_length"].count())

    print(df[numeric].sum())               # άθροισμα κάθε αριθμητικής στήλης
    print(df[numeric].mean())              # μέσος όρος κάθε αριθμητικής στήλης


def save_by_species(df, folder):
    species_paths = []
    for species, group in df.groupby("species"):
        new_folder = os.path.join(folder, f'{species}.csv')
        group.to_csv(new_folder)
        species_paths.append(new_folder)
    return species_paths

def species_means(df):
    """ function which returns the mean of every measurement per species"""
    return df.groupby("species").mean(numeric_only=True)
