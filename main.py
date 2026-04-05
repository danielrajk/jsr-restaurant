import streamlit as st
from db import get_conn, init_db
from payment import create_order

init_db()

st.set_page_config(page_title="RSJ Restaurant", layout="wide")

st.title("🍽 RSJ Restaurant (Tiruchendur)")

# ---------------- MENU ----------------
st.header("Menu")

conn = get_conn()
cur = conn.cursor()
cur.execute("SELECT * FROM menu")
menu = cur.fetchall()

cols = st.columns(3)

for i, item in enumerate(menu):
    with cols[i % 3]:
        if item[3]:
            st.image(item[3])
        st.markdown(f"### {item[1]}")
        st.write(f"₹{item[2]}")

        if st.button("Order", key=f"o{i}"):
            st.session_state.cart = item

# ---------------- CART ----------------
st.header("Cart")

if "cart" in st.session_state:
    item = st.session_state.cart
    st.write(item[1], "₹", item[2])

    if st.button("Pay Now"):
        order = create_order(item[2])
        st.success(f"Payment Order Created: {order['id']}")

# ---------------- ADMIN ----------------
st.sidebar.header("Admin")

name = st.sidebar.text_input("Food Name")
price = st.sidebar.number_input("Price", min_value=1)
image = st.sidebar.file_uploader("Upload Image", type=["jpg", "png"])

if st.sidebar.button("Add Item"):
    if image:
        img_bytes = image.read()

        conn = get_conn()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO menu (name, price, image) VALUES (%s, %s, %s)",
            (name, price, img_bytes)
        )
        conn.commit()
        conn.close()

        st.sidebar.success("Item added")
        st.rerun()