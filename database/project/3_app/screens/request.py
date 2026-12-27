from datetime import date

import streamlit as st

from db import run_procedure
from ui import account, choice, form_key, missing, options, page_header, save

page_header("Send a request", "Ask a question, ask for a quote or book a visit")

showrooms = options("SELECT ShowroomID, ShowroomName FROM showrooms ORDER BY ShowroomName", "ShowroomID", "ShowroomName")
products = options("SELECT ProductID, ProductName FROM ProductCatalog ORDER BY ProductName", "ProductID", "ProductName")

request_type = st.segmented_control("Type of request", ["Inquiry", "Quote", "Visit"], default="Inquiry", required=True)

with st.form(form_key("request")):
    left, right = st.columns(2)
    with left:
        name = st.text_input("Full name *")
        email = st.text_input("Email *")
        phone = st.text_input("Phone (8 digits) *", max_chars=8)
        city = st.text_input("City *", value="Sousse")
    with right:
        showroom = choice("Showroom", showrooms)
        product = choice("Product", products, empty="No specific product")
        quantity = st.number_input("Quantity", min_value=1, value=1)
        visit = st.date_input("Visit date", value=date.today()) if request_type == "Visit" else None
    message = st.text_area("Message *", max_chars=500)
    send = st.form_submit_button("Send", type="primary")

if send and not missing(name, email, phone, city, message):
    params = (name, email, phone, city, showroom, request_type, message, visit, product, quantity)
    save(lambda: run_procedure(account(), "SubmitRequest", params), "Your request was sent. We will contact you soon.")
