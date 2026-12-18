import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

apps = pd.read_csv("googleplaystore_clean.csv", parse_dates=["Last_Updated"])

print("shape:", apps.shape)
print(apps.dtypes)
print()

numeric_cols = ["Rating", "Reviews", "Installs", "Price", "Size_MB"]
print(apps[numeric_cols].describe().round(2))
print()

print("rating mean:", round(apps["Rating"].mean(), 2))
print("rating median:", apps["Rating"].median())
print("installs mean:", round(apps["Installs"].mean()))
print("installs median:", apps["Installs"].median())
print("size mean:", round(apps["Size_MB"].mean(), 2))
print("size median:", apps["Size_MB"].median())

print()

print(apps["Type"].value_counts())
print(apps["Type"].value_counts(normalize=True) * 100)
print()
print(apps["Content_Rating"].value_counts())
print()
print(apps["Installs_Group"].value_counts())
print()


category_counts = apps["Category"].value_counts()
print(category_counts.head(10))
print()

installs_by_cat = apps.groupby("Category")["Installs"].sum().sort_values(ascending=False)
print((installs_by_cat.head(10) / 1000000).round())
print()

avg_installs = apps.groupby("Category")["Installs"].mean().sort_values(ascending=False)
print((avg_installs.head(10) / 1000000).round(1))
print()

print(apps.groupby("Type").agg(
    Apps=("App", "count"),
    Avg_Rating=("Rating", "mean"),
    Median_Installs=("Installs", "median"),
    Avg_Price=("Price", "mean")
).round(2))
print()

paid = apps[apps["Type"] == "Paid"]
print("median price of a paid app:", paid["Price"].median())
print("percentage of paid apps under 5 dollars:", round((paid["Price"] < 5).mean() * 100, 1))
print()

rating_by_cat = apps.groupby("Category")["Rating"].mean().sort_values(ascending=False)
print("best 5:")
print(rating_by_cat.head(5).round(2))
print("worst 5:")
print(rating_by_cat.tail(5).round(2))
print()

corr = apps[numeric_cols].corr()
print(corr.round(2))
print()

print(apps.groupby("Installs_Group")["Rating"].mean().round(2))
print()

print(apps.groupby("Year_Updated").agg(
    Apps=("App", "count"),
    Avg_Rating=("Rating", "mean")
).round(2))
print()

print(apps.groupby("Content_Rating").agg(
    Apps=("App", "count"),
    Avg_Rating=("Rating", "mean"),
    Avg_Installs=("Installs", "mean")
).round(2))
print()

print(apps.sort_values("Reviews", ascending=False)[["App", "Category", "Reviews", "Installs", "Rating"]].head(10))
print()

if not os.path.exists("charts"):
    os.mkdir("charts")

sns.set_style("whitegrid")

plt.figure(figsize=(8, 5))
sns.histplot(apps["Rating"], bins=20, color="seagreen")
plt.title("Distribution of the app ratings")
plt.xlabel("Rating")
plt.ylabel("Number of apps")
plt.savefig("charts/1_rating_histogram.png")
plt.show()

plt.figure(figsize=(9, 5))
top10 = category_counts.head(10)
sns.barplot(x=top10.values, y=top10.index, color="steelblue")
plt.title("Top 10 categories by number of apps")
plt.xlabel("Number of apps")
plt.ylabel("")
plt.tight_layout()
plt.savefig("charts/2_top_categories.png")
plt.show()

plt.figure(figsize=(9, 5))
top10_inst = installs_by_cat.head(10) / 1000000000
sns.barplot(x=top10_inst.values, y=top10_inst.index, color="darkorange")
plt.title("Top 10 categories by total installs")
plt.xlabel("Total installs (billions)")
plt.ylabel("")
plt.tight_layout()
plt.savefig("charts/3_installs_by_category.png")
plt.show()

plt.figure(figsize=(7, 5))
sns.boxplot(x="Type", y="Rating", data=apps, color="lightgreen")
plt.title("Rating of free and paid apps")
plt.savefig("charts/4_rating_free_paid.png")
plt.show()

plt.figure(figsize=(7, 5))
sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Correlation between the numeric columns")
plt.tight_layout()
plt.savefig("charts/5_correlation_heatmap.png")
plt.show()

plt.figure(figsize=(6, 6))
type_counts = apps["Type"].value_counts()
plt.pie(type_counts, labels=type_counts.index, autopct="%1.1f%%", colors=["lightgreen", "salmon"])
plt.title("Free and paid apps")
plt.savefig("charts/6_free_paid_pie.png")
plt.show()

plt.figure(figsize=(8, 5))
per_year = apps["Year_Updated"].value_counts().sort_index()
plt.plot(per_year.index, per_year.values, marker="o")
plt.title("Number of apps by year of last update")
plt.xlabel("Year")
plt.ylabel("Number of apps")
plt.savefig("charts/7_apps_by_year.png")
plt.show()

print("charts saved in the folder charts")
