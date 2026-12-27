from datetime import date

import streamlit as st

from db import run_procedure
from ui import account, choice, execute, form_key, missing, options, page_header, save, select, table, user_id

STATUSES = ["New", "In Progress", "Closed", "Cancelled"]
TYPES = ["Inquiry", "Quote", "Visit"]

page_header("Inquiries, quotes and visits", "Requests sent by the customers")

customers = options("SELECT CustomerID, CONCAT(FullName, ' - ', Email) AS Label FROM customers ORDER BY FullName", "CustomerID", "Label")
showrooms = options("SELECT ShowroomID, ShowroomName FROM showrooms ORDER BY ShowroomName", "ShowroomID", "ShowroomName")
products = options("SELECT ProductID, CONCAT(SKU, ' - ', ProductName) AS Label FROM products WHERE IsActive = 1 ORDER BY SKU", "ProductID", "Label")
employees = options("SELECT UserID, FullName FROM UsersPublic WHERE IsActive = 1 ORDER BY FullName", "UserID", "FullName")
inquiries = options(
    "SELECT InquiryID, CONCAT('No ', InquiryID, ' - ', InquiryType, ' - ', Customer) AS Label FROM InquiryDetails ORDER BY InquiryID DESC",
    "InquiryID", "Label",
)

list_tab, add_tab, edit_tab, items_tab, delete_tab = st.tabs(["List", "Add", "Edit", "Products of a request", "Delete"])

with list_tab:
    one, two, three = st.columns([2, 1, 1])
    search = one.text_input("Search by customer or message")
    kind = two.selectbox("Type", ["All"] + TYPES)
    status = three.selectbox("Status", ["All"] + STATUSES)
    query = """SELECT InquiryID, InquiryType, Status, Customer, Phone, ShowroomName, Message, VisitDate, Employee, CreatedAt
    FROM InquiryDetails WHERE (Customer LIKE %s OR Message LIKE %s)"""
    params = [f"%{search}%", f"%{search}%"]
    if kind != "All":
        query += " AND InquiryType = %s"
        params.append(kind)
    if status != "All":
        query += " AND Status = %s"
        params.append(status)
    table(select(query + " ORDER BY CreatedAt DESC", tuple(params)))

with add_tab:
    kind = st.selectbox("Type of request", TYPES)
    with st.form(form_key("add_inquiry")):
        left, right = st.columns(2)
        with left:
            customer = choice("Customer *", customers)
            showroom = choice("Showroom *", showrooms)
            visit = st.date_input("Visit date *", value=date.today()) if kind == "Visit" else None
        with right:
            product = choice("Product", products, empty="No specific product")
            quantity = st.number_input("Quantity", value=1)
        message = st.text_area("Message *", max_chars=500)
        add = st.form_submit_button("Register request", type="primary")
    if add and not missing(message):
        values = (customer, showroom, kind, message, visit, product, quantity)
        save(lambda: run_procedure(account(), "RegisterInquiry", values, user_id()), "Request registered.")

with edit_tab:
    if inquiries:
        key = choice("Request to edit", inquiries, key="edit_inquiry")
        row = select("SELECT * FROM inquiries WHERE InquiryID = %s", (key,))[0]
        with st.form(f"edit_inquiry_{key}"):
            left, right = st.columns(2)
            status = left.selectbox("Status", STATUSES, STATUSES.index(row["Status"]))
            with right:
                employee = choice("Employee", employees, row["UserID"], empty="Not assigned")
            message = st.text_area("Message *", row["Message"], max_chars=500)
            visit = st.date_input("Visit date", row["VisitDate"]) if row["InquiryType"] == "Visit" else None
            edit = st.form_submit_button("Save changes", type="primary")
        if edit and not missing(message):
            execute("UPDATE inquiries SET Status = %s, UserID = %s, Message = %s, VisitDate = %s WHERE InquiryID = %s",
                    (status, employee, message, visit, key), f"Request {key} updated.")

with items_tab:
    if inquiries:
        key = choice("Request", inquiries, key="items_inquiry")
        items = select(
            """SELECT t.ProductID, p.ProductName, t.Quantity, t.QuotedPrice, t.Quantity * t.QuotedPrice AS LineTotal
            FROM inquiry_items AS t INNER JOIN products AS p ON t.ProductID = p.ProductID
            WHERE t.InquiryID = %s""", (key,)
        )
        table(items)
        total = sum(item["LineTotal"] or 0 for item in items)
        if total:
            st.markdown(f"**Total of the quote: {total:,.3f} TND**")
        with st.form(form_key("add_item")):
            one, two, three = st.columns([2, 1, 1])
            with one:
                product = choice("Product", products)
            quantity = two.number_input("Quantity", value=1)
            price = three.number_input("Quoted price (0 = no price)", value=0.0, step=10.0, format="%.3f")
            add = st.form_submit_button("Add or replace product", type="primary")
        if add:
            execute("REPLACE INTO inquiry_items (InquiryID, ProductID, Quantity, QuotedPrice) VALUES (%s, %s, %s, %s)",
                    (key, product, quantity, price if price != 0 else None), "Product saved in the request.")
        if items:
            item = choice("Product to remove", {row["ProductID"]: row["ProductName"] for row in items})
            if st.button("Remove product"):
                execute("DELETE FROM inquiry_items WHERE InquiryID = %s AND ProductID = %s", (key, item), "Product removed.")

with delete_tab:
    if inquiries:
        key = choice("Request to delete", inquiries, key="delete_inquiry")
        sure = st.checkbox("I confirm the deletion", key=form_key("sure_inquiry"))
        if st.button("Delete request", type="primary", disabled=not sure):
            execute("DELETE FROM inquiries WHERE InquiryID = %s", (key,), "Request deleted.")
