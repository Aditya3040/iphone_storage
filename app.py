import streamlit as st
import requests
import os
import base64

API_BASE = "http://localhost:8000"

st.set_page_config(page_title="iPhone Storage Dashboard", layout="wide")

# ---------------- LOGIN ----------------
if "token" not in st.session_state:
    st.title("Login")
    u = st.text_input("Username")
    p = st.text_input("Password", type="password")
    
    if st.button("Login"):
        r = requests.post(API_BASE + "/login", data={"username": u, "password": p})
        if r.status_code == 200:
            st.session_state["token"] = r.json()["token"]
            st.success("Logged in!")
            st.experimental_rerun()
        else:
            st.error("Invalid login")
    st.stop()

token = st.session_state["token"]

# ---------------- DASHBOARD ----------------
st.title("📱 iPhone Storage Manager")

UPLOAD_DIR = "../backend/uploads"
months = sorted(os.listdir(UPLOAD_DIR), reverse=True)

selected_month = st.selectbox("Select month", months)

month_path = os.path.join(UPLOAD_DIR, selected_month)
thumb_path = os.path.join(month_path, "thumbs")

files = sorted(os.listdir(thumb_path))

cols = st.columns(4)

i = 0
for f in files:
    fp = os.path.join(thumb_path, f)
    with cols[i % 4]:
        st.image(fp, caption=f)
    i += 1
