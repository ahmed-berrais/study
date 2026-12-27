import streamlit as st

from ui import choice, execute, form_key, is_admin, missing, page_header, select, table

page_header("Categories, collections and rooms", "Lists used to organize the products")

category_tab, collection_tab, room_tab = st.tabs(["Categories", "Collections", "Room types"])

with category_tab:
    search = st.text_input("Search a category")
    rows = select(
        """SELECT c.CategoryID, c.CategoryName, c.Description, COUNT(p.ProductID) AS Products
        FROM categories AS c LEFT JOIN products AS p ON c.CategoryID = p.CategoryID
        WHERE c.CategoryName LIKE %s
        GROUP BY c.CategoryID, c.CategoryName, c.Description ORDER BY c.CategoryName""", (f"%{search}%",)
    )
    table(rows)
    add_column, edit_column = st.columns(2)
    with add_column.form(form_key("add_category")):
        st.subheader("Add")
        name = st.text_input("Category name *")
        description = st.text_input("Description")
        if st.form_submit_button("Add category", type="primary") and not missing(name):
            execute("INSERT INTO categories (CategoryName, Description) VALUES (%s, %s)", (name, description), "Category added.")
    if rows:
        with edit_column.container(border=True):
            st.subheader("Edit or delete")
            records = {row["CategoryID"]: row for row in rows}
            key = choice("Category", {k: v["CategoryName"] for k, v in records.items()})
            name = st.text_input("New name *", records[key]["CategoryName"], key=f"category_name_{key}")
            description = st.text_input("New description", records[key]["Description"] or "", key=f"category_text_{key}")
            left, right = st.columns(2)
            if left.button("Save category", type="primary") and not missing(name):
                execute("UPDATE categories SET CategoryName = %s, Description = %s WHERE CategoryID = %s",
                        (name, description, key), "Category updated.")
            if is_admin() and right.button("Delete category"):
                execute("DELETE FROM categories WHERE CategoryID = %s", (key,), "Category deleted.")

with collection_tab:
    search = st.text_input("Search a collection")
    rows = select(
        """SELECT l.CollectionID, l.CollectionName, l.LaunchYear, COUNT(p.ProductID) AS Products
        FROM collections AS l LEFT JOIN products AS p ON l.CollectionID = p.CollectionID
        WHERE l.CollectionName LIKE %s
        GROUP BY l.CollectionID, l.CollectionName, l.LaunchYear ORDER BY l.CollectionName""", (f"%{search}%",)
    )
    table(rows, column_config={"LaunchYear": st.column_config.NumberColumn(format="%d")})
    add_column, edit_column = st.columns(2)
    with add_column.form(form_key("add_collection")):
        st.subheader("Add")
        name = st.text_input("Collection name *")
        year = st.number_input("Launch year *", value=2026)
        if st.form_submit_button("Add collection", type="primary") and not missing(name):
            execute("INSERT INTO collections (CollectionName, LaunchYear) VALUES (%s, %s)", (name, year), "Collection added.")
    if rows:
        with edit_column.container(border=True):
            st.subheader("Edit or delete")
            records = {row["CollectionID"]: row for row in rows}
            key = choice("Collection", {k: v["CollectionName"] for k, v in records.items()})
            name = st.text_input("New name *", records[key]["CollectionName"], key=f"collection_name_{key}")
            year = st.number_input("New launch year *", value=records[key]["LaunchYear"], key=f"collection_year_{key}")
            left, right = st.columns(2)
            if left.button("Save collection", type="primary") and not missing(name):
                execute("UPDATE collections SET CollectionName = %s, LaunchYear = %s WHERE CollectionID = %s",
                        (name, year, key), "Collection updated.")
            if is_admin() and right.button("Delete collection"):
                execute("DELETE FROM collections WHERE CollectionID = %s", (key,), "Collection deleted.")

with room_tab:
    search = st.text_input("Search a room type")
    rows = select(
        """SELECT r.RoomTypeID, r.RoomName, COUNT(p.ProductID) AS Products
        FROM room_types AS r LEFT JOIN products AS p ON r.RoomTypeID = p.RoomTypeID
        WHERE r.RoomName LIKE %s
        GROUP BY r.RoomTypeID, r.RoomName ORDER BY r.RoomName""", (f"%{search}%",)
    )
    table(rows)
    add_column, edit_column = st.columns(2)
    with add_column.form(form_key("add_room")):
        st.subheader("Add")
        name = st.text_input("Room name *")
        if st.form_submit_button("Add room type", type="primary") and not missing(name):
            execute("INSERT INTO room_types (RoomName) VALUES (%s)", (name,), "Room type added.")
    if rows:
        with edit_column.container(border=True):
            st.subheader("Edit or delete")
            records = {row["RoomTypeID"]: row["RoomName"] for row in rows}
            key = choice("Room type", records)
            name = st.text_input("New name *", records[key], key=f"room_name_{key}")
            left, right = st.columns(2)
            if left.button("Save room type", type="primary") and not missing(name):
                execute("UPDATE room_types SET RoomName = %s WHERE RoomTypeID = %s", (name, key), "Room type updated.")
            if is_admin() and right.button("Delete room type"):
                execute("DELETE FROM room_types WHERE RoomTypeID = %s", (key,), "Room type deleted.")
