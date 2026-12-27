import streamlit as st

from ui import current_user, is_admin

st.set_page_config(page_title="Showroom Meuble", page_icon=":material/chair:", layout="wide")

catalog = st.Page("screens/catalog.py", title="Catalog", icon=":material/storefront:")
request = st.Page("screens/request.py", title="Send an inquiry", icon=":material/mail:")
login = st.Page("screens/login.py", title="Staff login", icon=":material/login:")
dashboard = st.Page("screens/dashboard.py", title="Dashboard", icon=":material/dashboard:", default=True)
products = st.Page("screens/products.py", title="Products", icon=":material/chair:")
references = st.Page("screens/references.py", title="Categories & collections", icon=":material/category:")
stock = st.Page("screens/stock.py", title="Stock", icon=":material/inventory_2:")
customers = st.Page("screens/customers.py", title="Customers", icon=":material/group:")
inquiries = st.Page("screens/inquiries.py", title="Inquiries", icon=":material/forum:")
showrooms = st.Page("screens/showrooms.py", title="Showrooms", icon=":material/location_on:")
reports = st.Page("screens/reports.py", title="Reports", icon=":material/bar_chart:")
users = st.Page("screens/users.py", title="Users & roles", icon=":material/admin_panel_settings:")
audit = st.Page("screens/audit.py", title="Audit log", icon=":material/history:")

user = current_user()

if user is None:
    page = st.navigation({"Showroom": [catalog, request], "Team": [login]})
else:
    menu = {
        "Overview": [dashboard, reports],
        "Management": [products, references, stock, customers, inquiries],
    }
    if is_admin():
        menu["Administration"] = [showrooms, users, audit]
    page = st.navigation(menu)
    with st.sidebar:
        st.markdown(f"**{user['FullName']}**")
        st.caption(user["RoleName"])
        if st.button("Log out", icon=":material/logout:", width="stretch"):
            st.session_state.clear()
            st.rerun()

page.run()
