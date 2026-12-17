# Exam project: study sheet (keep this for yourself, it is not part of the submission)

Project folder: `python_exam_project/`. Run order: `cleaning.py` → `analysis.py` → `streamlit run app.py`.

## Dataset
- Kaggle **"Google Play Store Apps"** (by Lavanya Gupta), file `googleplaystore.csv`, collected from the Play Store in 2018.
- 10,841 rows × 13 columns. Only `Rating` is numeric when loaded. The rest is text.

## What was added in the repo since the last cheat sheet
- `python_exam_project.txt`: the project brief (deadline **18 Dec 2026**, submit on EDX by replying to the teacher's message).
- `EXAMEN _TP_URGENTTT/` photo: the same project on the whiteboard (numpy → pandas → matplotlib/seaborn → streamlit).
- No new course chapter. **Seaborn and Streamlit are new**: the course and labs only cover NumPy, pandas and basic matplotlib.

## cleaning.py: every decision and why (the teacher may ask these)
| Step | What | Why |
|---|---|---|
| Broken row | `Category == "1.9"` deleted (1 row) | values shifted one column → can't trust it |
| Duplicates | `drop_duplicates()` → 483 removed | identical rows = counted twice |
| Same app many times | sort by Reviews, `drop_duplicates(subset=["App"], keep="first")` → 9,659 | data scraped at different moments, keep the most recent (most reviews) |
| Reviews | `pd.to_numeric(errors="coerce")` | text → number |
| Installs | remove `,` and `+`, `astype("int64")` | "10,000+" → 10000 |
| Price | remove `$`, `astype("float64")` | "$4.99" → 4.99 |
| Size | own function `size_to_mb` with `if "M" in size` / `elif "k"` | "19M" → 19, "201k" → 0.2, "Varies with device" → NaN |
| Last Updated | `pd.to_datetime(errors="coerce")` | to use `.dt.year` |
| Category | `.str.replace("_", " ").str.title()` | "ART_AND_DESIGN" → "Art And Design" |
| Genres | `.str.split(";").str[0]` | keep the first genre |
| Rating NaN (1,463) | `groupby("Category").transform("median")` + `fillna` | never 0 (fake rating). Median because it isn't affected by outliers |
| Size NaN (1,228) | same, category median | same reason |
| Type NaN (1) | `"Free"` | its price is 0 |
| Android Ver NaN | `"Unknown"` | label for a category column |
| Current Ver | dropped | not used |
| Price 399.99 $ | **kept** | "I am rich" apps are real, not errors |
| Checks | `assert` no NaN, no duplicated app, rating ≤ 5 | validate before export |
| Export | `to_csv(index=False)` | no extra "Unnamed: 0" column |

Result: 10,841 → 9,659 rows (10.9 % removed).

## Main findings (numbers to remember)
- Rating mean 4.19, median 4.3 → skewed left (most apps 4–4.5).
- Installs median 100,000 but mean 7.8 M → a few huge apps pull the mean up (that's why we use the median).
- Most apps: Family 1,876, Game 946, Tools 829. Most installs: Game 13.5 B, Communication 11.0 B.
- Free 92.2 %. Paid apps rated a bit higher (4.27 vs 4.18) but installed far less (median 1,000 vs 100,000).
- Correlation reviews ↔ installs = 0.63 (strong). Rating ↔ anything is close to 0. **Correlation ≠ causation.**
- Updated in 2018: 65 % of apps, rating 4.23, vs 3.88 for apps last updated in 2012.
- Careful: the "Small" installs group has a higher rating than "Medium" partly because the missing ratings we filled with a median are mostly small apps. That's a limit of the imputation.

## The new libraries in 30 seconds
- **seaborn**: `sns.histplot`, `sns.barplot`, `sns.boxplot`, `sns.heatmap(corr, annot=True)`, `sns.scatterplot(hue="Type")`. It draws on top of matplotlib, so `plt.title`, `plt.xlabel` and `plt.savefig` still work.
- **Boxplot**: the box goes from Q1 to Q3, the line is the median, and the dots are outliers (beyond 1.5 × IQR).
- **Heatmap**: colour = correlation from −1 to +1.
- **Log scale** (`plt.xscale("log")`): needed because installs go from 0 to 1 billion.
- **streamlit**: the whole script reruns each time a widget changes. `st.sidebar.multiselect/radio/slider/selectbox` are the filters. The data is filtered with boolean masks like in the course, `st.metric` shows a number, `st.pyplot(fig)` shows a matplotlib figure, `st.dataframe` shows the table, and `st.download_button` lets the user download the filtered CSV.
- `fig, ax = plt.subplots()` is needed in Streamlit because `st.pyplot` takes a figure object.
