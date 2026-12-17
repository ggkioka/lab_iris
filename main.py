import os

from lab_iris import iristools

DATA_PATH = os.path.join("data", "Iris.csv")

print(DATA_PATH)
df = iristools.analysis.load_iris()
print(df)
iristools.analysis.basic_analytics()
