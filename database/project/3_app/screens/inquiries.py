import streamlit as st

from db import run_procedure
from ui import account, choice, execute, form_key, missing, options, page_header, save, select, table, user_id

STATUSES = ["New", "In Progress", "Closed", "Cancelled"]

page_header("Inquiries", "Questions sent by the customers")

customers = options("SELECT CustomerID, CONCAT(FullName, ' - ', Email) AS Label FROM customers ORDER BY FullName", "CustomerID", "Label")
showrooms = options("SELECT ShowroomID, ShowroomName FROM showrooms ORDER BY ShowroomName", "ShowroomID", "ShowroomName")
products = options("SELECT ProductID, CONCAT(SKU, ' - ', ProductName) AS Label FROM products WHERE IsActive = 1 ORDER BY SKU", "ProductID", "Label")
employees = options("SELECT UserID, FullName FROM UsersPublic WHERE IsActive = 1 ORDER BY FullName", "UserID", "FullName")
inquiries = options(
    "SELECT InquiryID, CONCAT('No ', InquiryID, ' - ', Customer) AS Label FROM InquiryDetails ORDER BY InquiryID DESC",
    "InquiryID", "Label",
)

list_tab, add_tab, edit_tab, items_tab, delete_tab = st.tabs(["List", "Add", "Edit", "Products of an inquiry", "Delete"])

with list_tab:
    left, right = st.columns([2, 1])
    search = left.text_input("Search by customer or message")
    status = right.selectbox("Status", ["All"] + STATUSES)
    query = """SELECT InquiryID, Status, Customer, Phone, ShowroomName, Message, Employee, CreatedAt
    FROM InquiryDetails WHERE (Customer LIKE %s OR Message LIKE %s)"""
    params = [f"%{search}%", f"%{search}%"]
    if status != "All":
        query += " AND Status = %s"
        params.append(status)
    table(select(query + " ORDER BY CreatedAt DESC", tuple(params)))

with add_tab:
    with st.form(form_key("add_inquiry")):
        left, right = st.columns(2)
        with left:
            customer = choice("Customer *", customers)
            showroom = choice("Showroom *", showrooms)
        with right:
            product = choice("Product", products, empty="No specific product")
            quantity = st.number_input("Quantity", value=1)
        message = st.text_area("Message *", max_chars=500)
        add = st.form_submit_button("Register inquiry", type="primary")
    if add and not missing(message):
        values = (customer, showroom, message, product, quantity)
        save(lambda: run_procedure(account(), "RegisterInquiry", values, user_id()), "Inquiry registered.")

with edit_tab:
    if inquiries:
        key = choice("Inquiry to edit", inquiries, key="edit_inquiry")
        row = select("SELECT * FROM inquiries WHERE InquiryID = %s", (key,))[0]
        with st.form(f"edit_inquiry_{key}"):
            left, right = st.columns(2)
            status = left.selectbox("Status", STATUSES, STATUSES.index(row["Status"]))
            with right:
                employee = choice("Employee", employees, row["UserID"], empty="Not assigned")
            message = st.text_area("Message *", row["Message"], max_chars=500)
            edit = st.form_submit_button("Save changes", type="primary")
        if edit and not missing(message):
            execute("UPDATE inquiries SET Status = %s, UserID = %s, Message = %s WHERE InquiryID = %s",
                    (status, employee, message, key), f"Inquiry {key} updated.")

with items_tab:
    if inquiries:
        key = choice("Inquiry", inquiries, key="items_inquiry")
        items = select(
            """SELECT t.ProductID, p.ProductName, t.Quantity, p.Price, t.Quantity * p.Price AS LineTotal
            FROM inquiry_items AS t INNER JOIN products AS p ON t.ProductID = p.ProductID
            WHERE t.InquiryID = %s""", (key,)
        )
        table(items)
        total = sum(item["LineTotal"] for item in items)
        if total:
            st.markdown(f"**Total: {total:,.3f} TND**")
        with st.form(form_key("add_item")):
            left, right = st.columns([2, 1])
            with left:
                product = choice("Product", products)
            quantity = right.number_input("Quantity", value=1)
            add = st.form_submit_button("Add or replace product", type="primary")
        if add:
            execute("REPLACE INTO inquiry_items (InquiryID, ProductID, Quantity) VALUES (%s, %s, %s)",
                    (key, product, quantity), "Product saved in the inquiry.")
        if items:
            item = choice("Product to remove", {row["ProductID"]: row["ProductName"] for row in items})
            if st.button("Remove product"):
                execute("DELETE FROM inquiry_items WHERE InquiryID = %s AND ProductID = %s", (key, item), "Product removed.")

with delete_tab:
    if inquiries:
        key = choice("Inquiry to delete", inquiries, key="delete_inquiry")
        sure = st.checkbox("I confirm the deletion", key=form_key("sure_inquiry"))
        if st.button("Delete inquiry", type="primary", disabled=not sure):
            execute("DELETE FROM inquiries WHERE InquiryID = %s", (key,), "Inquiry deleted.")
