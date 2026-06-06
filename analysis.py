import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data.csv")

print("\nTop Companies Hiring:\n")
print(df["Company"].value_counts().head(10))

print("\nTop Locations:\n")
print(df["Location"].value_counts().head(10))

print("\nMost In-Demand Skills:\n")
print(df["Skills"].value_counts().head(10))

# Visualization
df["Location"].value_counts().head(5).plot(kind="bar")
plt.title("Top Job Locations for Data Analyst Roles")
plt.xlabel("Location")
plt.ylabel("Count")
plt.tight_layout()
plt.show()