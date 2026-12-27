import streamlit as st

from ui import choice, execute, form_key, missing, options, page_header, select, table

page_header("Customers", "People who contacted our showrooms")

customers = options("SELECT CustomerID, CONCAT(FullName, ' - ', Email) AS Label FROM customers ORDER BY FullName", "CustomerID", "Label")

list_tab, add_tab, edit_tab, delete_tab = st.tabs(["List", "Add", "Edit", "Delete"])

with list_tab:
    left, right = st.columns([2, 1])
    search = left.text_input("Search by name, email or phone")
    cities = [row["City"] for row in select("SELECT DISTINCT City FROM customers ORDER BY City")]
    city = right.selectbox("City", ["All"] + cities)
    query = """SELECT c.CustomerID, c.FullName, c.Email, c.Phone, c.City, c.CreatedAt, v.TotalInquiries
    FROM customers AS c INNER JOIN CustomerInquirySummary AS v ON c.CustomerID = v.CustomerID
    WHERE (c.FullName LIKE %s OR c.Email LIKE %s OR c.Phone LIKE %s)"""
    params = [f"%{search}%"] * 3
    if city != "All":
        query += " AND c.City = %s"
        params.append(city)
    table(select(query + " ORDER BY c.FullName", tuple(params)))

with add_tab:
    with st.form(form_key("add_customer")):
        name = st.text_input("Full name *")
        email = st.text_input("Email *")
        phone = st.text_input("Phone (8 digits) *")
        city = st.text_input("City *", "Sousse")
        add = st.form_submit_button("Add customer", type="primary")
    if add and not missing(name, email, phone, city):
        execute("INSERT INTO customers (FullName, Email, Phone, City) VALUES (%s, %s, %s, %s)",
                (name, email, phone, city), f"Customer {name} added.")

with edit_tab:
    if customers:
        key = choice("Customer to edit", customers, key="edit_customer")
        row = select("SELECT * FROM customers WHERE CustomerID = %s", (key,))[0]
        with st.form(f"edit_customer_{key}"):
            name = st.text_input("Full name *", row["FullName"])
            email = st.text_input("Email *", row["Email"])
            phone = st.text_input("Phone (8 digits) *", row["Phone"])
            city = st.text_input("City *", row["City"])
            edit = st.form_submit_button("Save changes", type="primary")
        if edit and not missing(name, email, phone, city):
            execute("UPDATE customers SET FullName = %s, Email = %s, Phone = %s, City = %s WHERE CustomerID = %s",
                    (name, email, phone, city, key), f"Customer {name} updated.")

with delete_tab:
    if customers:
        st.write("A customer who has inquiries cannot be deleted.")
        key = choice("Customer to delete", customers, key="delete_customer")
        sure = st.checkbox("I confirm the deletion", key=form_key("sure_customer"))
        if st.button("Delete customer", type="primary", disabled=not sure):
            execute("DELETE FROM customers WHERE CustomerID = %s", (key,), "Customer deleted.")
