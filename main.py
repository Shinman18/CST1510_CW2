
import streamlit as st
from app_model.db import connect_db
from app_model.records import initialize_records
from app_model.schema import create_table
from app_model.users import register_user, login_user

st.set_page_config(page_title="User Registration and Login", page_icon=":key:")

conn = connect_db()
create_table(conn)
initialize_records(conn)

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

tab1, tab2 = st.tabs(["Register", "Login"])

with tab1:
    st.title("User Registration")

    with st.form("register_form"):
        new_username = st.text_input("Choose a Username")
        new_password = st.text_input("Choose a Password", type="password")
        submitted = st.form_submit_button("Register")

        if submitted:
            ok, msg = register_user(conn, new_username, new_password)

            if ok:
                st.success(msg)
            else:
                st.error(msg)

with tab2:
    st.title("User Login")

    if not st.session_state.logged_in:
        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            login_submitted = st.form_submit_button("Log in")

        if login_submitted:
            ok, msg = login_user(conn, username, password)

            if ok:
                st.session_state.logged_in = True
                st.rerun()
            else:
                st.error("Incorrect login.")

    else:
        st.success("You are logged in!")
