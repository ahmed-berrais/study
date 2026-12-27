import streamlit as st

from ui import page_header, select, table

page_header("Audit log", "Every change on products, stock and inquiries, written by the triggers")

one, two, three = st.columns(3)
name = one.selectbox("Table", ["All", "products", "inventory", "inquiries"])
action = two.selectbox("Action", ["All", "INSERT", "UPDATE", "DELETE"])
search = three.text_input("Search in the details")

query = """SELECT a.LogID, a.LoggedAt, a.TableName, a.ActionType, a.RecordID, a.Details,
COALESCE(u.FullName, 'Visitor or direct SQL') AS DoneBy, a.DbUser
FROM audit_logs AS a LEFT JOIN users AS u ON a.UserID = u.UserID
WHERE COALESCE(a.Details, '') LIKE %s"""
params = [f"%{search}%"]
if name != "All":
    query += " AND a.TableName = %s"
    params.append(name)
if action != "All":
    query += " AND a.ActionType = %s"
    params.append(action)

table(select(query + " ORDER BY a.LogID DESC LIMIT 200", tuple(params)))
