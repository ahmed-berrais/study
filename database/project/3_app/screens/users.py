import streamlit as st

from auth import hash_password
from ui import choice, execute, form_key, missing, options, page_header, select, table, user_id

page_header("Users and roles", "Accounts of the team")

roles = options("SELECT RoleID, RoleName FROM roles ORDER BY RoleName", "RoleID", "RoleName")
showrooms = options("SELECT ShowroomID, ShowroomName FROM showrooms ORDER BY ShowroomName", "ShowroomID", "ShowroomName")
users = options("SELECT UserID, FullName FROM users ORDER BY FullName", "UserID", "FullName")

list_tab, add_tab, edit_tab, delete_tab, role_tab = st.tabs(["List", "Add", "Edit", "Delete", "Roles"])

with list_tab:
    left, right = st.columns([2, 1])
    search = left.text_input("Search by name or email")
    role = right.selectbox("Role", ["All"] + list(roles.values()))
    query = "SELECT * FROM UsersPublic WHERE (FullName LIKE %s OR Email LIKE %s)"
    params = [f"%{search}%", f"%{search}%"]
    if role != "All":
        query += " AND RoleName = %s"
        params.append(role)
    table(select(query + " ORDER BY FullName", tuple(params)))

with add_tab:
    with st.form(form_key("add_user")):
        name = st.text_input("Full name *")
        email = st.text_input("Email *")
        password = st.text_input("Password (8 characters minimum) *", type="password")
        role_id = choice("Role *", roles)
        showroom_id = choice("Showroom", showrooms, empty="No showroom")
        add = st.form_submit_button("Add user", type="primary")
    if add and not missing(name, email, password):
        if len(password) < 8:
            st.warning("The password must have at least 8 characters.")
        else:
            execute("INSERT INTO users (FullName, Email, PasswordHash, RoleID, ShowroomID) VALUES (%s, %s, %s, %s, %s)",
                    (name, email, hash_password(password), role_id, showroom_id), f"User {name} added.")

with edit_tab:
    key = choice("User to edit", users, key="edit_user")
    row = select("SELECT FullName, Email, RoleID, ShowroomID, IsActive FROM users WHERE UserID = %s", (key,))[0]
    with st.form(f"edit_user_{key}"):
        name = st.text_input("Full name *", row["FullName"])
        email = st.text_input("Email *", row["Email"])
        password = st.text_input("New password (empty = no change)", type="password")
        role_id = choice("Role *", roles, row["RoleID"], disabled=key == user_id())
        showroom_id = choice("Showroom", showrooms, row["ShowroomID"], empty="No showroom")
        active = st.checkbox("Active", row["IsActive"] == 1, disabled=key == user_id())
        edit = st.form_submit_button("Save changes", type="primary")
    if edit and not missing(name, email):
        if password and len(password) < 8:
            st.warning("The password must have at least 8 characters.")
        else:
            query = "UPDATE users SET FullName = %s, Email = %s, RoleID = %s, ShowroomID = %s, IsActive = %s"
            params = [name, email, role_id, showroom_id, int(active)]
            if password:
                query += ", PasswordHash = %s"
                params.append(hash_password(password))
            execute(query + " WHERE UserID = %s", (*params, key), f"User {name} updated.")

with delete_tab:
    others = {k: v for k, v in users.items() if k != user_id()}
    if others:
        key = choice("User to delete", others, key="delete_user")
        sure = st.checkbox("I confirm the deletion", key=form_key("sure_user"))
        if st.button("Delete user", type="primary", disabled=not sure):
            execute("DELETE FROM users WHERE UserID = %s", (key,), "User deleted.")

with role_tab:
    table(select(
        """SELECT r.RoleID, r.RoleName, COUNT(u.UserID) AS Users
        FROM roles AS r LEFT JOIN users AS u ON r.RoleID = u.RoleID
        GROUP BY r.RoleID, r.RoleName"""
    ))
    st.write("**Admin** has every permission. **Staff** manages products, stock, customers and inquiries.")
