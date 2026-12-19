import os
from iristools import analysis,files, plots


DATA_PATH = os.path.join("data", "Iris.csv")
OUTPUT_FOLDER = "output"

files.ensure_folder(OUTPUT_FOLDER)
print(files.file_info(DATA_PATH), files.count_lines(DATA_PATH), "γραμμές")

df = analysis.load_iris(DATA_PATH)
print(df.head())
analysis.basic_analytics(df)
means = analysis.species_means(df)
print(means)

analysis.save_by_species(df, OUTPUT_FOLDER)
plots.scatter_petals(df, os.path.join(OUTPUT_FOLDER, "petals.png"))
plots.bar_means(means, "petal_length", os.path.join(OUTPUT_FOLDER, "petal_length_means.png"))

files.write_text(os.path.join(OUTPUT_FOLDER, "summary.txt"), str(means.round(3)))
print("Αρχεία στο output:", os.listdir(OUTPUT_FOLDER))
