# Import pandas to work with the CSV file.
import pandas as pd

# Load the third-class passenger data.
third_class = pd.read_csv("third_class.csv")

# Calculate the mean survival rate for each sex.
survival = third_class.groupby("Sex").agg({"Survived": "mean"})

# Save the summary to survival.csv.
survival.to_csv("survival.csv")
