import streamlit as st

from ui import ICONS, page_header, select

page_header("Our furniture", "Sofas, tables, beds and lighting from our showrooms")

categories = [row["CategoryName"] for row in select("SELECT DISTINCT CategoryName FROM ProductCatalog ORDER BY CategoryName")]
rooms = [row["RoomName"] for row in select("SELECT DISTINCT RoomName FROM ProductCatalog ORDER BY RoomName")]

one, two, three, four = st.columns([2, 1, 1, 1.5])
search = one.text_input("Search", placeholder="Product name")
category = two.selectbox("Category", ["All"] + categories)
room = three.selectbox("Room", ["All"] + rooms)
prices = four.slider("Price (TND)", 0, 5000, (0, 5000), step=50)

query = "SELECT * FROM ProductCatalog WHERE ProductName LIKE %s AND Price BETWEEN %s AND %s"
params = [f"%{search}%", prices[0], prices[1]]
if category != "All":
    query += " AND CategoryName = %s"
    params.append(category)
if room != "All":
    query += " AND RoomName = %s"
    params.append(room)
query += " ORDER BY CategoryName, ProductName"

products = select(query, tuple(params))
st.caption(f"{len(products)} product(s)")

for start in range(0, len(products), 3):
    columns = st.columns(3)
    for column, product in zip(columns, products[start:start + 3]):
        with column.container(border=True, height="stretch"):
            icon = ICONS.get(product["CategoryName"], "chair")
            st.markdown(f"## :primary[:material/{icon}:]")
            st.markdown(f"**{product['ProductName']}**")
            st.caption(f"{product['CategoryName']} · {product['RoomName']} · {product['SKU']}")
            st.write(product["Description"] or "")
            if product["Material"]:
                st.caption(
                    f"{product['Material']}, {product['Color']} · "
                    f"{product['WidthCm']} x {product['DepthCm']} x {product['HeightCm']} cm"
                )
            st.markdown(f"#### {product['Price']:,.3f} TND")
            if product["TotalStock"] > 0:
                places = select("SELECT ShowroomName FROM AvailableProducts WHERE SKU = %s", (product["SKU"],))
                st.badge("In stock", color="green", icon=":material/check:")
                st.caption(", ".join(place["ShowroomName"].replace("Showroom ", "") for place in places))
            else:
                st.badge("Out of stock", color="red", icon=":material/close:")
