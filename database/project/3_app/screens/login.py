import streamlit as st
from mysql.connector import Error

from auth import login
from db import error_message

left, center, right = st.columns([1, 1.2, 1])

with center:
    st.title("Staff login")
    st.caption("Showroom Meuble management")
    with st.form("login"):
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")
        send = st.form_submit_button("Log in", type="primary", width="stretch")
    if send:
        try:
            user = login(email.strip(), password)
        except Error as error:
            st.error(error_message(error))
            st.stop()
        if user:
            st.session_state.user = user
            st.rerun()
        st.error("Wrong email or password.")
