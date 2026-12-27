import streamlit as st

from db import run_procedure
from ui import account, choice, execute, form_key, options, page_header, save, select, table, user_id

page_header("Stock", "Quantity of each product in each showroom")

products = options("SELECT ProductID, CONCAT(SKU, ' - ', ProductName) AS Label FROM products ORDER BY SKU", "ProductID", "Label")
showrooms = options("SELECT ShowroomID, ShowroomName FROM showrooms ORDER BY ShowroomName", "ShowroomID", "ShowroomName")

list_tab, move_tab, transfer_tab, edit_tab, delete_tab = st.tabs(["List", "Add or remove units", "Transfer", "Edit minimum", "Delete"])

with list_tab:
    one, two, three = st.columns([2, 1.5, 1])
    search = one.text_input("Search a product")
    showroom = two.selectbox("Showroom", [None] + list(showrooms), format_func=lambda k: showrooms.get(k, "All"))
    low = three.checkbox("Only low stock")
    query = """SELECT p.SKU, p.ProductName, s.ShowroomName, i.Quantity, i.MinQuantity,
    IF(i.Quantity <= i.MinQuantity, 'Order now', 'OK') AS Decision, i.LastUpdate
    FROM inventory AS i
    INNER JOIN products AS p ON i.ProductID = p.ProductID
    INNER JOIN showrooms AS s ON i.ShowroomID = s.ShowroomID
    WHERE p.ProductName LIKE %s"""
    params = [f"%{search}%"]
    if showroom:
        query += " AND i.ShowroomID = %s"
        params.append(showroom)
    if low:
        query += " AND i.Quantity <= i.MinQuantity"
    table(select(query + " ORDER BY p.SKU, s.ShowroomName", tuple(params)))

with move_tab:
    with st.form(form_key("move")):
        product = choice("Product", products)
        showroom = choice("Showroom", showrooms)
        change = st.number_input("Change (+ to add, - to remove)", value=1)
        send = st.form_submit_button("Update stock", type="primary")
    if send:
        save(lambda: run_procedure(account(), "UpdateStock", (product, showroom, change), user_id()), "Stock updated.")

with transfer_tab:
    with st.form(form_key("transfer")):
        product = choice("Product", products)
        left, right = st.columns(2)
        with left:
            source = choice("From", showrooms)
        with right:
            target = choice("To", showrooms)
        quantity = st.number_input("Quantity", value=1)
        send = st.form_submit_button("Transfer", type="primary")
    if send:
        save(lambda: run_procedure(account(), "TransferStock", (product, source, target, quantity), user_id()), "Transfer done.")

rows = select(
    """SELECT i.ProductID, i.ShowroomID, i.Quantity, i.MinQuantity,
    CONCAT(p.SKU, ' - ', p.ProductName, ' / ', s.ShowroomName) AS Label
    FROM inventory AS i
    INNER JOIN products AS p ON i.ProductID = p.ProductID
    INNER JOIN showrooms AS s ON i.ShowroomID = s.ShowroomID
    ORDER BY p.SKU, s.ShowroomName"""
)
lines = {(row["ProductID"], row["ShowroomID"]): row for row in rows}
labels = {key: row["Label"] for key, row in lines.items()}

with edit_tab:
    if lines:
        key = choice("Stock line", labels, key="edit_stock")
        minimum = st.number_input("Minimum quantity", value=lines[key]["MinQuantity"], key=f"minimum_{key}")
        if st.button("Save minimum", type="primary"):
            execute("UPDATE inventory SET MinQuantity = %s WHERE ProductID = %s AND ShowroomID = %s",
                    (minimum, *key), "Minimum quantity updated.")

with delete_tab:
    if lines:
        key = choice("Stock line", labels, key="delete_stock")
        st.write(f"Quantity in this showroom: **{lines[key]['Quantity']}**")
        sure = st.checkbox("I confirm the deletion", key=form_key("sure_stock"))
        if st.button("Delete stock line", type="primary", disabled=not sure):
            execute("DELETE FROM inventory WHERE ProductID = %s AND ShowroomID = %s", key, "Stock line deleted.")
