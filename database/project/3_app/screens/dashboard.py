import streamlit as st

from ui import current_user, page_header, select, table

page_header(f"Hello {current_user()['FullName'].split()[0]}", "Situation of the showrooms today")

numbers = select(
    """SELECT (SELECT COUNT(ProductID) FROM products WHERE IsActive = 1) AS Products,
    (SELECT COUNT(CustomerID) FROM customers) AS Customers,
    (SELECT COUNT(InquiryID) FROM inquiries WHERE Status = 'New') AS NewInquiries,
    (SELECT COUNT(*) FROM LowStockItems) AS LowStock,
    (SELECT SUM(TotalValue) FROM StockValue) AS StockValue"""
)[0]

columns = st.columns(5)
columns[0].metric("Active products", numbers["Products"], border=True)
columns[1].metric("Customers", numbers["Customers"], border=True)
columns[2].metric("New inquiries", numbers["NewInquiries"], border=True)
columns[3].metric("Low stock items", numbers["LowStock"], border=True)
columns[4].metric("Stock value (TND)", f"{numbers['StockValue'] or 0:,.0f}", border=True)

left, right = st.columns(2)

with left:
    st.subheader("Items to order")
    table(select(
        """SELECT ProductName AS Product, REPLACE(ShowroomName, 'Showroom ', '') AS Showroom, Quantity, MinQuantity AS Minimum
        FROM LowStockItems ORDER BY Quantity"""
    ))

with right:
    st.subheader("Inquiries waiting for an answer")
    table(select(
        """SELECT Customer, InquiryType AS Type, REPLACE(ShowroomName, 'Showroom ', '') AS Showroom,
        DATEDIFF(CURRENT_DATE, CreatedAt) AS Days
        FROM InquiryDetails WHERE Status = 'New' ORDER BY CreatedAt"""
    ))
