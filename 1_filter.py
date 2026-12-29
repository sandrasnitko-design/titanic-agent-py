# Import pandas to work with the CSV file.
import pandas as pd

# Load the Titanic data from titanic.csv.
titanic = pd.read_csv("titanic.csv")

# Keep only passengers in third class.
third_class = titanic.loc[titanic["Pclass"] == 3]

# Save the filtered data without adding a row index column.
third_class.to_csv("third_class.csv", index=False)
