# Import pandas to load the summary data.
import pandas as pd

# Import pyplot to add labels and display the graph.
import matplotlib.pyplot as plt

# Load the mean survival data from survival.csv.
survival = pd.read_csv("survival.csv")

# Create a bar graph of mean survival by sex.
survival.plot(x="Sex", y="Survived", kind="bar", legend=False)

# Label the horizontal axis.
plt.xlabel("Sex")

# Label the vertical axis.
plt.ylabel("Mean survival")

# Add a title to the graph.
plt.title("Mean survival by sex")

# Save the graph to survival.png.
plt.savefig("survival.png")

# Display the graph.
plt.show()
