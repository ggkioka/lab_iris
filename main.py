import os

from iristools import analysis

DATA_PATH = os.path.join("data", "Iris.csv")

print(DATA_PATH)
df = analysis.load_iris(DATA_PATH)
print(df)
analysis.basic_analytics(df)
