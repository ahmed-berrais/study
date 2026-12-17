# Python Project - Data Analysis Lifecycle
# Part 1 : load, explore and clean the Google Play Store dataset
# Dataset : "Google Play Store Apps" from Kaggle (file googleplaystore.csv)

import pandas as pd
import numpy as np

# ---------------------------------------------------------------
# 1. Load the data
# ---------------------------------------------------------------
apps_raw = pd.read_csv("googleplaystore.csv")
apps = apps_raw.copy()   # we keep the raw data untouched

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

# look at the text columns to see the strange values
for col in ["Category", "Type", "Content Rating", "Installs"]:
    print(col, ":", apps[col].unique())
    print()

# what we notice :
# - Rating is the only numeric column, Reviews / Size / Installs / Price are text
# - Installs looks like "10,000+" and Price like "$4.99"
# - Size has "M", "k" and "Varies with device"
# - there is a category called "1.9" and a Type "0" -> one broken row
# - Rating max is 19 but ratings must be between 1 and 5


# ---------------------------------------------------------------
# 2. Missing values
# ---------------------------------------------------------------
print("===== MISSING VALUES =====")
print(apps.isna().sum())
print()
missing_pct = apps.isna().mean().sort_values(ascending=False) * 100
print("Percentage of missing values per column:")
print(missing_pct.round(2))
print()


# ---------------------------------------------------------------
# 3. The broken row (inconsistency)
# ---------------------------------------------------------------
print("===== BROKEN ROW =====")
broken = apps[apps["Category"] == "1.9"]
print(broken)
# the values of this row are shifted by one column (Category is missing),
# so the row cannot be trusted -> we delete it
apps = apps[apps["Category"] != "1.9"]
print("Rows after removing the broken row:", len(apps))
print()


# ---------------------------------------------------------------
# 4. Duplicates
# ---------------------------------------------------------------
print("===== DUPLICATES =====")
print("Fully duplicated rows:", apps.duplicated().sum())
before = len(apps)
apps = apps.drop_duplicates()
print(before, "->", len(apps))
print()

# some apps are still there many times with a different number of reviews
# (the data was collected at different moments)
print("Apps that still appear more than once:", apps["App"].duplicated().sum())
print(apps[apps["App"] == "ROBLOX"][["App", "Category", "Rating", "Reviews"]])
print()


# ---------------------------------------------------------------
# 5. Correct the data types
# ---------------------------------------------------------------
print("===== DATA TYPES =====")

# Reviews : text -> number
apps["Reviews"] = pd.to_numeric(apps["Reviews"], errors="coerce")

# now we can keep, for each app, the line with the most reviews (the most recent one)
apps = apps.sort_values("Reviews", ascending=False)
apps = apps.drop_duplicates(subset=["App"], keep="first")
print("Rows after keeping one line per app:", len(apps))

# Installs : "10,000+" -> 10000
apps["Installs"] = apps["Installs"].str.replace(",", "")
apps["Installs"] = apps["Installs"].str.replace("+", "")
apps["Installs"] = apps["Installs"].astype("int64")

# Price : "$4.99" -> 4.99
apps["Price"] = apps["Price"].str.replace("$", "")
apps["Price"] = apps["Price"].astype("float64")


# Size : "19M" -> 19.0 , "201k" -> 0.2 , "Varies with device" -> NaN
def size_to_mb(size):
    if "M" in size:
        return float(size.replace("M", ""))
    elif "k" in size:
        return float(size.replace("k", "")) / 1024
    else:
        return np.nan


apps["Size_MB"] = apps["Size"].apply(size_to_mb)
apps = apps.drop(columns="Size")

# Last Updated : "January 7, 2018" -> real date
apps["Last Updated"] = pd.to_datetime(apps["Last Updated"], errors="coerce")

print(apps.dtypes)
print()


# ---------------------------------------------------------------
# 6. Text cleaning
# ---------------------------------------------------------------
# "ART_AND_DESIGN" -> "Art And Design"
apps["Category"] = apps["Category"].str.replace("_", " ").str.title()

# some apps have 2 genres like "Puzzle;Brain Games" -> we keep the first one
apps["Genres"] = apps["Genres"].str.split(";").str[0]

# remove spaces at the beginning / end of the app names
apps["App"] = apps["App"].str.strip()

print("Categories:", apps["Category"].nunique())
print(apps["Category"].unique())
print()


# ---------------------------------------------------------------
# 7. Handle the missing values
# ---------------------------------------------------------------
print("===== HANDLE MISSING VALUES =====")
print(apps.isna().sum())
print()

# Type : only 1 missing, its price is 0 so it is a free app
print(apps[apps["Type"].isna()][["App", "Type", "Price"]])
apps["Type"] = apps["Type"].fillna("Free")

# Rating : about 13 % missing. we don't put 0 (it would be a fake rating).
# we use the median rating of the same category (median because of outliers)
category_median = apps.groupby("Category")["Rating"].transform("median")
apps["Rating"] = apps["Rating"].fillna(category_median)

# Size_MB : "Varies with device" -> median size of the same category
category_size = apps.groupby("Category")["Size_MB"].transform("median")
apps["Size_MB"] = apps["Size_MB"].fillna(category_size)
apps["Size_MB"] = apps["Size_MB"].round(2)

# Android Ver : few missing -> label "Unknown"
apps["Android Ver"] = apps["Android Ver"].fillna("Unknown")

# Current Ver is not useful for our analysis -> we drop the column
apps = apps.drop(columns="Current Ver")

print(apps.isna().sum())
print()


# ---------------------------------------------------------------
# 8. Impossible values (check)
# ---------------------------------------------------------------
print("Rating min / max:", apps["Rating"].min(), apps["Rating"].max())
print("Price min / max:", apps["Price"].min(), apps["Price"].max())
# some apps cost 399.99 $ ("I am rich" apps). It is strange but it is real,
# so we keep them and we will be careful with the mean of the price
print(apps[apps["Price"] > 200][["App", "Category", "Price", "Installs"]])
print()


# ---------------------------------------------------------------
# 9. New columns
# ---------------------------------------------------------------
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


# ---------------------------------------------------------------
# 10. Validate and export
# ---------------------------------------------------------------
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
