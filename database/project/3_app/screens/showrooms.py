from datetime import date

import streamlit as st

from ui import choice, execute, form_key, missing, options, page_header, select, table

page_header("Showrooms", "Locations and contact details")

showrooms = options("SELECT ShowroomID, ShowroomName FROM showrooms ORDER BY ShowroomName", "ShowroomID", "ShowroomName")

list_tab, add_tab, edit_tab, delete_tab = st.tabs(["List", "Add", "Edit", "Delete"])

with list_tab:
    search = st.text_input("Search by name or city")
    table(select("SELECT * FROM showrooms WHERE ShowroomName LIKE %s OR City LIKE %s ORDER BY ShowroomName",
                 (f"%{search}%", f"%{search}%")))

with add_tab:
    with st.form(form_key("add_showroom")):
        name = st.text_input("Showroom name *")
        address = st.text_input("Address *")
        city = st.text_input("City *")
        phone = st.text_input("Phone (8 digits) *")
        email = st.text_input("Email *")
        opening = st.date_input("Opening date", date.today())
        add = st.form_submit_button("Add showroom", type="primary")
    if add and not missing(name, address, city, phone, email):
        execute(
            """INSERT INTO showrooms (ShowroomName, Address, City, Phone, Email, OpeningDate)
            VALUES (%s, %s, %s, %s, %s, %s)""",
            (name, address, city, phone, email, opening), f"{name} added.")

with edit_tab:
    if showrooms:
        key = choice("Showroom to edit", showrooms, key="edit_showroom")
        row = select("SELECT * FROM showrooms WHERE ShowroomID = %s", (key,))[0]
        with st.form(f"edit_showroom_{key}"):
            name = st.text_input("Showroom name *", row["ShowroomName"])
            address = st.text_input("Address *", row["Address"])
            city = st.text_input("City *", row["City"])
            phone = st.text_input("Phone (8 digits) *", row["Phone"])
            email = st.text_input("Email *", row["Email"])
            opening = st.date_input("Opening date", row["OpeningDate"])
            edit = st.form_submit_button("Save changes", type="primary")
        if edit and not missing(name, address, city, phone, email):
            execute(
                """UPDATE showrooms SET ShowroomName = %s, Address = %s, City = %s, Phone = %s, Email = %s, OpeningDate = %s
                WHERE ShowroomID = %s""",
                (name, address, city, phone, email, opening, key), f"{name} updated.")

with delete_tab:
    if showrooms:
        st.write("A showroom that still has stock, users or inquiries cannot be deleted.")
        key = choice("Showroom to delete", showrooms, key="delete_showroom")
        sure = st.checkbox("I confirm the deletion", key=form_key("sure_showroom"))
        if st.button("Delete showroom", type="primary", disabled=not sure):
            execute("DELETE FROM showrooms WHERE ShowroomID = %s", (key,), "Showroom deleted.")
