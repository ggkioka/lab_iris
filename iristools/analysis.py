import pandas as pd
import os
from iristools import stats

def load_iris(path):
    """ function used to load the csv and create two new columns: petal area and petal size"""
    df = pd.read_csv(path)
    print(df.columns)
    df["PetalSize"] = df["PetalLengthCm"] * df["PetalWidthCm"]
    sizes = []
    for length in df["PetalWidthCm"]:
        sizes.append(stats.petal_size(length))
    df["PetalSize"] = sizes
    # or simpler we can use the apply function: df["petal_size"] = df["petal_length"].apply(petal_size)
    return df

def basic_analytics(df):
    """ function to perform basic analytics"""
    print(df.head(10))
    print(f"Shape: {df.shape}")
    print(f"Columns: {list(df.columns)}")
    print(df.describe())
    print(df["Species"].value_counts())    # how many flowers per species
    print(df["Species"].unique())          # the unique species
    print(df.sort_values("PetalLengthCm", ascending=False).head(5))  # the 5 longest petals
    print(df.isna().sum())                 # how many values are missing per column

    print(df.iloc[0:3])                    # select rows 0, 1, 2
    print(df.loc[df["Species"] == "Iris-setosa"].head(3))    # select only "setosa" rows
    ## Feel free to try other ways of using loc and iloc.
    # For more information see here:
    # - https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.iloc.html
    # - https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.loc.html

    print(df["Species"].head(3))                        # select one column
    print(df[["Species", "SepalLengthCm"]].head(3))      # select two columns

    numeric = ["SepalLengthCm", "SepalWidthCm", "PetalLengthCm", "PetalWidthCm"]
    print(f"Sum: {df["PetalLengthCm"].sum()}")
    print("Mean:", df["PetalLengthCm"].mean())
    print("Min:", df["PetalLengthCm"].min(), "Max:", df["PetalLengthCm"].max())
    print("Count:", df["PetalLengthCm"].count())

    print(df[numeric].sum())               # άθροισμα κάθε αριθμητικής στήλης
    print(df[numeric].mean())              # μέσος όρος κάθε αριθμητικής στήλης


def save_by_species(df, folder):
    species_paths = []
    for species, group in df.groupby("Species"):
        new_folder = os.path.join(folder, f'{species}.csv')
        group.to_csv(new_folder)
        species_paths.append(new_folder)
    return species_paths

def species_means(df):
    """ function which returns the mean of every measurement per species"""
    return df.groupby("Species").mean(numeric_only=True)
