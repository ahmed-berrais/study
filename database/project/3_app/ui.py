import streamlit as st
from mysql.connector import Error

from db import run_select, run_write, error_message

ICONS = {
    "Sofas": "weekend",
    "Tables": "table_restaurant",
    "Chairs": "chair_alt",
    "Beds": "bed",
    "Storage": "shelves",
    "Lighting": "light",
}


def current_user():
    return st.session_state.get("user")


def account():
    user = current_user()
    if user is None:
        return "customer"
    return "admin" if user["RoleName"] == "Admin" else "staff"


def user_id():
    user = current_user()
    return user["UserID"] if user else None


def is_admin():
    return account() == "admin"


def select(query, params=()):
    try:
        return run_select(account(), query, params)
    except Error as error:
        st.error(error_message(error))
        st.stop()


def execute(query, params, success):
    save(lambda: run_write(account(), query, params, user_id()), success)


def save(action, success):
    try:
        action()
    except Error as error:
        st.error(error_message(error))
        return
    st.session_state.message = success
    st.session_state.saves = st.session_state.get("saves", 0) + 1
    st.rerun()


def form_key(name):
    return f"{name}_{st.session_state.get('saves', 0)}"


def page_header(title, text):
    st.title(title)
    st.caption(text)
    place = st.empty()
    message = st.session_state.pop("message", None)
    if message:
        place.success(message, icon=":material/check_circle:")


def table(rows, **options):
    if rows:
        st.dataframe(rows, width="stretch", hide_index=True, **options)
        st.caption(f"{len(rows)} record(s)")
    else:
        st.info("No record found.")


def options(query, key, label):
    return {row[key]: row[label] for row in select(query)}


def choice(label, values, current=None, empty=None, **more):
    keys = list(values)
    if empty is not None:
        keys = [None] + keys
    index = keys.index(current) if current in keys else 0
    return st.selectbox(label, keys, index=index, format_func=lambda k: empty if k is None else values[k], **more)


def missing(*fields):
    if any(not str(field or "").strip() for field in fields):
        st.warning("Please fill in all the required fields (*).")
        return True
    return False
