import streamlit as st
import bcrypt
from app_model.db import connect_db
from app_model.users import register_user, login_user

st.set_page_config(page_title="User Registration and Login", page_icon=":key:")

conn = connect_db()

if "users" not in st.session_state:
    st.session_state.users = {} # username -> hashed password

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False



def register(username, password):
    if username in st.session_state.users:
        return False
    st.session_state.users[username] = bcrypt.hashpw(password.encode(), bcrypt.gensalt())
    return True

def login(username, password):
    hashed = st.session_state.users.get(username)
    if hashed is None:
        return False
    return bcrypt.checkpw(password.encode(), hashed)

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
                if register(new_username, new_password):
                    st.success(f"Registered {new_username}.")
            else:
                st.error(msg)
                st.error("Username already exists.")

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
            st.success(f"You are logged in!")