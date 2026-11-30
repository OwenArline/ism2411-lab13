# ISM2411 - Lab 13: First DataFrame / Retail Sales Explorer
#
# Self-Assessment 1:
# A boolean filter checks each row against a condition and keeps only the rows
# where the condition is True. For example, filtering for the South region
# removes rows from other regions without changing the original DataFrame.
#
# Self-Assessment 2:
# df["revenue"] returns a one-dimensional Series, while df[["revenue"]]
# returns a two-dimensional DataFrame. The difference matters when a method
# expects a table instead of a single column.
#
# Self-Assessment 3:
# I would choose pandas because I can repeat the same analysis on thousands
# of orders by running a script. In Excel I would have to repeat some of the
# filtering, sorting, and exporting steps by hand for each new dataset.

from pathlib import Path
import pandas as pd

DATA_DIR = Path("data")
SOURCE = DATA_DIR / "retail_sales.csv"
OUTPUT = DATA_DIR / "explored.csv"


# --- Exercise 1: Load it ---
print("\n--- Exercise 1: Load it ---")
if not SOURCE.is_file():
    raise FileNotFoundError(
        f"Missing {SOURCE}. Download retail_sales.csv from the Lab 13 page "
        "and save it inside the data folder."
    )

df = pd.read_csv("data/retail_sales.csv")
print("First five rows:")
print(df.head())
print("Shape:", df.shape)
print("Columns:", df.columns.tolist())
print("Data types:")
print(df.dtypes)


# --- Exercise 2: Filter by region ---
print("\n--- Exercise 2: Filter by region ---")
south = df[df["region"] == "South"]
print("South row count:", len(south))
print(south.head())


# --- Exercise 3: Top 5 by revenue ---
print("\n--- Exercise 3: Top 5 by revenue ---")
top_five = df.sort_values("revenue", ascending=False).head(5)
print(top_five)


# --- Exercise 4: Two-condition filter ---
print("\n--- Exercise 4: Two-condition filter ---")
big_south = df[(df["region"] == "South") & (df["revenue"] > 1000)]
print("South orders above $1,000:", len(big_south))
print(big_south.head())


# --- Exercise 5: New column ---
print("\n--- Exercise 5: New column ---")
df["per_unit"] = df["revenue"] / df["quantity"]
print(df.head())
print("Mean per-unit price:", df["per_unit"].mean())


# --- Exercise 6: Unique values ---
print("\n--- Exercise 6: Unique values ---")
print("Unique regions:")
print(df["region"].unique())
print("Rows per region:")
print(df["region"].value_counts(dropna=False))


# --- Exercise 7: Select columns ---
print("\n--- Exercise 7: Select columns ---")
selected = df[["region", "product", "revenue"]]
print("Selected columns shape:", selected.shape)
print(selected.head())


# --- Exercise 8: Save ---
print("\n--- Exercise 8: Save ---")
df.to_csv("data/explored.csv", index=False)
print("Saved:", OUTPUT.resolve())
print("File exists:", OUTPUT.is_file())
with OUTPUT.open("r", encoding="utf-8") as file:
    print("Header:", file.readline().strip())
