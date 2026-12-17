# Python Project - Data Analysis Lifecycle
# Part 3 : Streamlit application to explore the Google Play Store apps
# run it with :  streamlit run app.py

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st

st.set_page_config(page_title="Google Play Store Apps", layout="wide")

apps = pd.read_csv("googleplaystore_clean.csv", parse_dates=["Last_Updated"])

st.title("Google Play Store Apps - Data Explorer")
st.write("Dataset from Kaggle : about 9 600 Android apps (after cleaning) with their category, "
         "rating, number of reviews, installs, size and price.")

# ---------------------------------------------------------------
# Sidebar : filters
# ---------------------------------------------------------------
st.sidebar.header("Filters")

all_categories = sorted(apps["Category"].unique())
categories = st.sidebar.multiselect("Category", all_categories)

app_type = st.sidebar.radio("Type", ["All", "Free", "Paid"])

all_content = sorted(apps["Content_Rating"].unique())
content = st.sidebar.multiselect("Content rating", all_content)

min_rating, max_rating = st.sidebar.slider("Rating", 1.0, 5.0, (1.0, 5.0), step=0.1)

min_installs = st.sidebar.selectbox("Minimum installs",
                                    [0, 1000, 10000, 100000, 1000000, 10000000, 100000000])

year_min = int(apps["Year_Updated"].min())
year_max = int(apps["Year_Updated"].max())
years = st.sidebar.slider("Year of last update", year_min, year_max, (year_min, year_max))

# apply the filters
filtered = apps.copy()
if len(categories) > 0:
    filtered = filtered[filtered["Category"].isin(categories)]
if app_type != "All":
    filtered = filtered[filtered["Type"] == app_type]
if len(content) > 0:
    filtered = filtered[filtered["Content_Rating"].isin(content)]
filtered = filtered[(filtered["Rating"] >= min_rating) & (filtered["Rating"] <= max_rating)]
filtered = filtered[filtered["Installs"] >= min_installs]
filtered = filtered[(filtered["Year_Updated"] >= years[0]) & (filtered["Year_Updated"] <= years[1])]

if len(filtered) == 0:
    st.warning("No app matches these filters. Try to change them.")
    st.stop()

# ---------------------------------------------------------------
# Key statistics
# ---------------------------------------------------------------
st.header("Key statistics")
col1, col2, col3, col4 = st.columns(4)
col1.metric("Number of apps", len(filtered))
col2.metric("Average rating", round(filtered["Rating"].mean(), 2))
col3.metric("Median installs", f"{int(filtered['Installs'].median()):,}")
paid_pct = (filtered["Type"] == "Paid").mean() * 100
col4.metric("Paid apps", f"{paid_pct:.1f} %")

if st.checkbox("Show the descriptive statistics"):
    st.dataframe(filtered[["Rating", "Reviews", "Installs", "Price", "Size_MB"]].describe().round(2))

# ---------------------------------------------------------------
# Charts
# ---------------------------------------------------------------
st.header("Charts")

left, right = st.columns(2)

with left:
    st.subheader("Number of apps by category")
    top_n = st.slider("How many categories", 5, 20, 10)
    cat_counts = filtered["Category"].value_counts().head(top_n)
    fig, ax = plt.subplots()
    sns.barplot(x=cat_counts.values, y=cat_counts.index, color="steelblue", ax=ax)
    ax.set_xlabel("Number of apps")
    ax.set_ylabel("")
    st.pyplot(fig)

with right:
    st.subheader("Distribution of the ratings")
    bins = st.slider("Number of bins", 5, 40, 20)
    fig, ax = plt.subplots()
    sns.histplot(filtered["Rating"], bins=bins, color="seagreen", ax=ax)
    ax.set_xlabel("Rating")
    ax.set_ylabel("Number of apps")
    st.pyplot(fig)

left, right = st.columns(2)

with left:
    st.subheader("Rating by type")
    fig, ax = plt.subplots()
    sns.boxplot(x="Type", y="Rating", data=filtered, hue="Type", palette="Set2", ax=ax)
    st.pyplot(fig)

with right:
    st.subheader("Reviews vs installs")
    fig, ax = plt.subplots()
    sns.scatterplot(x="Reviews", y="Installs", data=filtered, hue="Type", alpha=0.5, ax=ax)
    ax.set_xscale("log")
    ax.set_yscale("log")
    st.pyplot(fig)

st.subheader("Compare categories")
column = st.selectbox("Value to compare", ["Rating", "Installs", "Reviews", "Size_MB", "Price"])
calc = st.radio("Calculation", ["mean", "median", "sum"], horizontal=True)
by_cat = filtered.groupby("Category")[column].agg(calc).sort_values(ascending=False)
fig, ax = plt.subplots(figsize=(10, 4))
sns.barplot(x=by_cat.index, y=by_cat.values, color="darkorange", ax=ax)
ax.set_xlabel("")
ax.set_ylabel(calc + " of " + column)
plt.xticks(rotation=90)
st.pyplot(fig)

st.subheader("Correlation heatmap")
fig, ax = plt.subplots(figsize=(7, 4))
corr = filtered[["Rating", "Reviews", "Installs", "Price", "Size_MB"]].corr()
sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".2f", ax=ax)
st.pyplot(fig)

st.subheader("Number of apps by year of last update")
per_year = filtered["Year_Updated"].value_counts().sort_index()
st.line_chart(per_year)

# ---------------------------------------------------------------
# Data table + search
# ---------------------------------------------------------------
st.header("Explore the apps")
search = st.text_input("Search an app by name")
table = filtered
if search != "":
    table = table[table["App"].str.contains(search, case=False, regex=False)]

sort_col = st.selectbox("Sort by", ["Installs", "Reviews", "Rating", "Price", "Size_MB"])
table = table.sort_values(sort_col, ascending=False)

st.write(len(table), "apps")
st.dataframe(table[["App", "Category", "Rating", "Reviews", "Installs", "Type", "Price",
                    "Size_MB", "Content_Rating", "Last_Updated"]].head(200))

st.download_button("Download the filtered data (CSV)",
                   table.to_csv(index=False),
                   file_name="apps_filtered.csv")
