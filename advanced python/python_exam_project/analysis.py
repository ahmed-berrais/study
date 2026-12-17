import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

apps = pd.read_csv("googleplaystore_clean.csv", parse_dates=["Last_Updated"])

print("Shape:", apps.shape)
print(apps.dtypes)
print()

print("===== DESCRIPTIVE STATISTICS =====")
numeric_cols = ["Rating", "Reviews", "Installs", "Price", "Size_MB"]
print(apps[numeric_cols].describe().round(2))
print()

print("Rating  -> mean:", round(apps["Rating"].mean(), 2), "| median:", apps["Rating"].median())
print("Installs -> mean:", round(apps["Installs"].mean()), "| median:", apps["Installs"].median())
print("Size_MB -> mean:", round(apps["Size_MB"].mean(), 2), "| median:", apps["Size_MB"].median())

print()

print(apps["Type"].value_counts())
print(apps["Type"].value_counts(normalize=True) * 100)
print()
print(apps["Content_Rating"].value_counts())
print()
print(apps["Installs_Group"].value_counts())
print()

print("===== QUESTIONS =====")

print("Q1. Top 10 categories by number of apps")
category_counts = apps["Category"].value_counts()
print(category_counts.head(10))
print()

print("Q2. Top 10 categories by total installs")
installs_by_cat = apps.groupby("Category")["Installs"].sum().sort_values(ascending=False)
print((installs_by_cat.head(10) / 1000000).round())
print()

print("Same thing but with the average installs per app")
avg_installs = apps.groupby("Category")["Installs"].mean().sort_values(ascending=False)
print((avg_installs.head(10) / 1000000).round(1))
print()

print("Q3. Free vs Paid")
print(apps.groupby("Type").agg(
    Apps=("App", "count"),
    Avg_Rating=("Rating", "mean"),
    Median_Installs=("Installs", "median"),
    Avg_Price=("Price", "mean")
).round(2))
print()

paid = apps[apps["Type"] == "Paid"]
print("Median price of a paid app:", paid["Price"].median())
print("Paid apps under 5 $:", round((paid["Price"] < 5).mean() * 100, 1), "%")
print()

print("Q4. Average rating by category")
rating_by_cat = apps.groupby("Category")["Rating"].mean().sort_values(ascending=False)
print("Best 5:")
print(rating_by_cat.head(5).round(2))
print("Worst 5:")
print(rating_by_cat.tail(5).round(2))
print()

print("Q5. Correlation matrix")
corr = apps[numeric_cols].corr()
print(corr.round(2))
print()

print("Q6. Average rating by installs group")
print(apps.groupby("Installs_Group")["Rating"].mean().round(2))
print()

print("Q7. Apps and average rating by year of last update")
print(apps.groupby("Year_Updated").agg(
    Apps=("App", "count"),
    Avg_Rating=("Rating", "mean")
).round(2))
print()

print("Q8. Content rating")
print(apps.groupby("Content_Rating").agg(
    Apps=("App", "count"),
    Avg_Rating=("Rating", "mean"),
    Avg_Installs=("Installs", "mean")
).round(2))
print()

print("Q9. The 10 apps with the most reviews")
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
sns.boxplot(x="Type", y="Rating", data=apps, palette="Set2", hue="Type")
plt.title("Rating of free and paid apps")
plt.savefig("charts/4_rating_free_paid.png")
plt.show()

plt.figure(figsize=(7, 5))
sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Correlation between the numeric columns")
plt.tight_layout()
plt.savefig("charts/5_correlation_heatmap.png")
plt.show()

plt.figure(figsize=(8, 5))
sns.scatterplot(x="Reviews", y="Installs", data=apps, hue="Type", alpha=0.5)
plt.xscale("log")
plt.yscale("log")
plt.title("Reviews vs Installs (log scale)")
plt.savefig("charts/6_reviews_vs_installs.png")
plt.show()

plt.figure(figsize=(6, 6))
type_counts = apps["Type"].value_counts()
plt.pie(type_counts, labels=type_counts.index, autopct="%1.1f%%", colors=["lightgreen", "salmon"])
plt.title("Free and paid apps")
plt.savefig("charts/7_free_paid_pie.png")
plt.show()

plt.figure(figsize=(8, 5))
per_year = apps["Year_Updated"].value_counts().sort_index()
plt.plot(per_year.index, per_year.values, marker="o")
plt.title("Number of apps by year of last update")
plt.xlabel("Year")
plt.ylabel("Number of apps")
plt.savefig("charts/8_apps_by_year.png")
plt.show()

plt.figure(figsize=(9, 5))
order = ["Small (< 10K)", "Medium (10K - 1M)", "Large (1M - 100M)", "Huge (100M +)"]
sns.boxplot(x="Installs_Group", y="Size_MB", data=apps, order=order, color="lightblue")
plt.title("App size by number of installs")
plt.xlabel("")
plt.ylabel("Size (MB)")
plt.savefig("charts/9_size_by_installs.png")
plt.show()

print("Charts saved in the folder charts")
