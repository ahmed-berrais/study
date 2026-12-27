import streamlit as st

from db import run_procedure, run_transaction
from ui import account, choice, execute, form_key, missing, options, page_header, save, select, table, user_id

page_header("Products", "Search, add, edit and delete the furniture")

categories = options("SELECT CategoryID, CategoryName FROM categories ORDER BY CategoryName", "CategoryID", "CategoryName")
collections = options("SELECT CollectionID, CollectionName FROM collections ORDER BY CollectionName", "CollectionID", "CollectionName")
rooms = options("SELECT RoomTypeID, RoomName FROM room_types ORDER BY RoomName", "RoomTypeID", "RoomName")
showrooms = options("SELECT ShowroomID, ShowroomName FROM showrooms ORDER BY ShowroomName", "ShowroomID", "ShowroomName")
products = options("SELECT ProductID, CONCAT(SKU, ' - ', ProductName) AS Label FROM products ORDER BY SKU", "ProductID", "Label")

list_tab, add_tab, edit_tab, image_tab, delete_tab = st.tabs(["List", "Add", "Edit", "Images", "Delete"])

with list_tab:
    one, two, three = st.columns([2, 1, 1])
    search = one.text_input("Search by name or SKU")
    category = two.selectbox("Category", [None] + list(categories), format_func=lambda k: categories.get(k, "All"))
    state = three.selectbox("State", ["All", "Active", "Inactive"])
    query = """SELECT p.ProductID, p.SKU, p.ProductName, c.CategoryName, l.CollectionName, r.RoomName, p.Price,
    s.Material, s.Color, IF(p.IsActive = 1, 'Active', 'Inactive') AS State
    FROM products AS p
    INNER JOIN categories AS c ON p.CategoryID = c.CategoryID
    INNER JOIN room_types AS r ON p.RoomTypeID = r.RoomTypeID
    LEFT JOIN collections AS l ON p.CollectionID = l.CollectionID
    LEFT JOIN product_specifications AS s ON p.ProductID = s.ProductID
    WHERE (p.ProductName LIKE %s OR p.SKU LIKE %s)"""
    params = [f"%{search}%", f"%{search}%"]
    if category:
        query += " AND p.CategoryID = %s"
        params.append(category)
    if state != "All":
        query += " AND p.IsActive = %s"
        params.append(1 if state == "Active" else 0)
    table(select(query + " ORDER BY p.SKU", tuple(params)))

with add_tab:
    with st.form(form_key("add_product")):
        left, right = st.columns(2)
        with left:
            sku = st.text_input("SKU (8 characters) *", placeholder="SOF-0004")
            name = st.text_input("Product name *")
            price = st.number_input("Price (TND) *", value=0.0, step=10.0, format="%.3f")
            category_id = choice("Category *", categories)
            collection_id = choice("Collection", collections, empty="No collection")
            room_id = choice("Room *", rooms)
            description = st.text_area("Description")
        with right:
            material = st.text_input("Material *")
            color = st.text_input("Color *")
            width = st.number_input("Width (cm) *", value=0)
            depth = st.number_input("Depth (cm) *", value=0)
            height = st.number_input("Height (cm) *", value=0)
            showroom_id = choice("First showroom *", showrooms)
            quantity = st.number_input("Starting quantity *", value=0)
        add = st.form_submit_button("Add product", type="primary")
    if add and not missing(sku, name, material, color):
        values = (sku, name, description, price, category_id, collection_id, room_id, material, color,
                  width, depth, height, showroom_id, quantity)
        save(lambda: run_procedure(account(), "AddProduct", values, user_id()), f"Product {name} added.")

with edit_tab:
    if products:
        product_id = choice("Product to edit", products, key="edit_product")
        row = select(
            """SELECT p.*, s.Material, s.Color, s.WidthCm, s.DepthCm, s.HeightCm
            FROM products AS p LEFT JOIN product_specifications AS s ON p.ProductID = s.ProductID
            WHERE p.ProductID = %s""", (product_id,)
        )[0]
        with st.form(f"edit_product_{product_id}"):
            left, right = st.columns(2)
            with left:
                sku = st.text_input("SKU (8 characters) *", row["SKU"])
                name = st.text_input("Product name *", row["ProductName"])
                price = st.number_input("Price (TND) *", value=float(row["Price"]), step=10.0, format="%.3f")
                category_id = choice("Category *", categories, row["CategoryID"])
                collection_id = choice("Collection", collections, row["CollectionID"], empty="No collection")
                room_id = choice("Room *", rooms, row["RoomTypeID"])
            with right:
                material = st.text_input("Material *", row["Material"] or "")
                color = st.text_input("Color *", row["Color"] or "")
                width = st.number_input("Width (cm) *", value=row["WidthCm"] or 0)
                depth = st.number_input("Depth (cm) *", value=row["DepthCm"] or 0)
                height = st.number_input("Height (cm) *", value=row["HeightCm"] or 0)
                active = st.checkbox("Active", row["IsActive"] == 1)
            description = st.text_area("Description", row["Description"] or "")
            edit = st.form_submit_button("Save changes", type="primary")
        if edit and not missing(sku, name, material, color):
            steps = [
                ("""UPDATE products SET SKU = %s, ProductName = %s, Description = %s, Price = %s, CategoryID = %s,
                CollectionID = %s, RoomTypeID = %s, IsActive = %s WHERE ProductID = %s""",
                 (sku, name, description, price, category_id, collection_id, room_id, int(active), product_id)),
                ("""UPDATE product_specifications SET Material = %s, Color = %s, WidthCm = %s, DepthCm = %s,
                HeightCm = %s WHERE ProductID = %s""",
                 (material, color, width, depth, height, product_id)),
            ]
            save(lambda: run_transaction(account(), steps, user_id()), f"Product {name} updated.")

with image_tab:
    if products:
        product_id = choice("Product", products, key="image_product")
        images = select("SELECT ImageID, FileName, AltText FROM product_images WHERE ProductID = %s", (product_id,))
        table(images)
        with st.form(form_key("add_image")):
            left, right = st.columns(2)
            file_name = left.text_input("File name *", placeholder="sof-0001-front.jpg")
            alt_text = right.text_input("Description of the image")
            add = st.form_submit_button("Add image", type="primary")
        if add and not missing(file_name):
            execute("INSERT INTO product_images (FileName, AltText, ProductID) VALUES (%s, %s, %s)",
                    (file_name, alt_text, product_id), "Image added.")
        if images:
            image_id = choice("Image to delete", {row["ImageID"]: row["FileName"] for row in images})
            if st.button("Delete image"):
                execute("DELETE FROM product_images WHERE ImageID = %s", (image_id,), "Image deleted.")

with delete_tab:
    if products:
        st.write("A product that appears in a customer request cannot be deleted. Make it inactive instead.")
        product_id = choice("Product to delete", products, key="delete_product")
        sure = st.checkbox("I confirm the deletion", key=form_key("sure_product"))
        if st.button("Delete product", type="primary", disabled=not sure):
            execute("DELETE FROM products WHERE ProductID = %s", (product_id,), "Product deleted.")
