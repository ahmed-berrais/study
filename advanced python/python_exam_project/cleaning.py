import pandas as pd
import numpy as np

apps_raw = pd.read_csv("googleplaystore.csv")
apps = apps_raw.copy()

print("===== FIRST LOOK =====")
print(apps.head(10))
print()
print("Number of rows:", apps.shape[0])
print("Number of columns:", apps.shape[1])
print(apps.columns)
print()
apps.info()
print()
print(apps.describe())
print()
print(apps.nunique())
print()

for col in ["Category", "Type", "Content Rating", "Installs"]:
    print(col, ":", apps[col].unique())
    print()

print("===== MISSING VALUES =====")
print(apps.isna().sum())
print()
missing_pct = apps.isna().mean().sort_values(ascending=False) * 100
print("Percentage of missing values per column:")
print(missing_pct.round(2))
print()

print("===== BROKEN ROW =====")
broken = apps[apps["Category"] == "1.9"]
print(broken)

apps = apps[apps["Category"] != "1.9"]
print("Rows after removing the broken row:", len(apps))
print()

print("===== DUPLICATES =====")
print("Fully duplicated rows:", apps.duplicated().sum())
before = len(apps)
apps = apps.drop_duplicates()
print(before, "->", len(apps))
print()

print("Apps that still appear more than once:", apps["App"].duplicated().sum())
print(apps[apps["App"] == "ROBLOX"][["App", "Category", "Rating", "Reviews"]])
print()

print("===== DATA TYPES =====")

apps["Reviews"] = pd.to_numeric(apps["Reviews"], errors="coerce")

apps = apps.sort_values("Reviews", ascending=False)
apps = apps.drop_duplicates(subset=["App"], keep="first")
print("Rows after keeping one line per app:", len(apps))

apps["Installs"] = apps["Installs"].str.replace(",", "")
apps["Installs"] = apps["Installs"].str.replace("+", "")
apps["Installs"] = apps["Installs"].astype("int64")

apps["Price"] = apps["Price"].str.replace("$", "")
apps["Price"] = apps["Price"].astype("float64")


def size_to_mb(size):
    if "M" in size:
        return float(size.replace("M", ""))
    elif "k" in size:
        return float(size.replace("k", "")) / 1024
    else:
        return np.nan


apps["Size_MB"] = apps["Size"].apply(size_to_mb)
apps = apps.drop(columns="Size")

apps["Last Updated"] = pd.to_datetime(apps["Last Updated"], errors="coerce")

print(apps.dtypes)
print()

apps["Category"] = apps["Category"].str.replace("_", " ").str.title()

apps["Genres"] = apps["Genres"].str.split(";").str[0]

apps["App"] = apps["App"].str.strip()

print("Categories:", apps["Category"].nunique())
print(apps["Category"].unique())
print()

print("===== HANDLE MISSING VALUES =====")
print(apps.isna().sum())
print()

print(apps[apps["Type"].isna()][["App", "Type", "Price"]])
apps["Type"] = apps["Type"].fillna("Free")

category_median = apps.groupby("Category")["Rating"].transform("median")
apps["Rating"] = apps["Rating"].fillna(category_median)

category_size = apps.groupby("Category")["Size_MB"].transform("median")
apps["Size_MB"] = apps["Size_MB"].fillna(category_size)
apps["Size_MB"] = apps["Size_MB"].round(2)

apps["Android Ver"] = apps["Android Ver"].fillna("Unknown")

apps = apps.drop(columns="Current Ver")

print(apps.isna().sum())
print()

print("Rating min / max:", apps["Rating"].min(), apps["Rating"].max())
print("Price min / max:", apps["Price"].min(), apps["Price"].max())

print(apps[apps["Price"] > 200][["App", "Category", "Price", "Installs"]])
print()

apps["Year_Updated"] = apps["Last Updated"].dt.year


def installs_group(n):
    if n < 10000:
        return "Small (< 10K)"
    elif n < 1000000:
        return "Medium (10K - 1M)"
    elif n < 100000000:
        return "Large (1M - 100M)"
    else:
        return "Huge (100M +)"


apps["Installs_Group"] = apps["Installs"].apply(installs_group)

apps = apps.rename(columns={"Content Rating": "Content_Rating",
                            "Last Updated": "Last_Updated",
                            "Android Ver": "Android_Ver"})

apps = apps.sort_values("App")
apps = apps.reset_index(drop=True)

assert apps.isna().sum().sum() == 0
assert apps["App"].duplicated().sum() == 0
assert apps["Rating"].max() <= 5

apps.to_csv("googleplaystore_clean.csv", index=False)

check = pd.read_csv("googleplaystore_clean.csv")
print("Same shape after reloading:", check.shape == apps.shape)

print("===== SUMMARY =====")
print("Raw rows:", len(apps_raw))
print("Clean rows:", len(apps))
removed = (len(apps_raw) - len(apps)) / len(apps_raw) * 100
print(f"Removed: {removed:.1f} %")
print(apps.head())
