Python Project - Data Analysis Lifecycle
Dataset : Google Play Store Apps (Kaggle)

Files
  googleplaystore.csv         original dataset (from Kaggle, not modified)
  googleplaystore_clean.csv   cleaned dataset (made by cleaning.py)
  cleaning.py                 load, explore and clean the data
  analysis.py                 descriptive statistics, questions and charts
  app.py                      Streamlit application
  charts/                     the charts made by analysis.py
  report.pdf / report.docx    the report (3 pages)

How to run (in this order, from this folder)
  pip install pandas numpy matplotlib seaborn streamlit
  python cleaning.py
  python analysis.py
  streamlit run app.py
