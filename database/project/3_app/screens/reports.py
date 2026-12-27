import streamlit as st

from ui import page_header, select, table

page_header("Reports", "Simple reports built with SQL queries and views")

left, right = st.columns(2)

with left:
    st.subheader("Stock value by showroom (TND)")
    rows = select("SELECT ShowroomName, TotalUnits, TotalValue FROM StockValue ORDER BY TotalValue DESC")
    for row in rows:
        row["TotalValue"] = float(row["TotalValue"])
        row["ShowroomName"] = row["ShowroomName"].replace("Showroom ", "")
    if rows:
        st.bar_chart(rows, x="ShowroomName", y="TotalValue", x_label="", y_label="", horizontal=True, color="#1F5C4A", sort="-TotalValue")
    table(rows)

with right:
    st.subheader("Most requested products (units)")
    rows = select(
        """SELECT p.ProductName, SUM(t.Quantity) AS Requested
        FROM inquiry_items AS t INNER JOIN products AS p ON t.ProductID = p.ProductID
        GROUP BY p.ProductName ORDER BY SUM(t.Quantity) DESC, p.ProductName LIMIT 5"""
    )
    for row in rows:
        row["Requested"] = int(row["Requested"])
    if rows:
        st.bar_chart(rows, x="ProductName", y="Requested", x_label="", y_label="", horizontal=True, color="#1F5C4A", sort="-Requested")
    table(rows)

st.subheader("Categories")
table(select(
    """SELECT c.CategoryName, COUNT(p.ProductID) AS Products, ROUND(AVG(p.Price), 3) AS AveragePrice,
    MIN(p.Price) AS Cheapest, MAX(p.Price) AS MostExpensive
    FROM categories AS c INNER JOIN products AS p ON c.CategoryID = p.CategoryID
    GROUP BY c.CategoryName ORDER BY AVG(p.Price) DESC"""
))

st.subheader("Customers")
table(select("SELECT * FROM CustomerInquirySummary ORDER BY TotalInquiries DESC, FullName"))
