import streamlit as st

st.set_page_config(
    page_title="Saim Shoe Shop",
    page_icon="👞"
)

st.title("👞 Saim Shoe Shop")
st.subheader("Simple POS System")

# Products
products = {
    "Leather Shoes": 4500,
    "Sneakers": 3200,
    "Sandals": 2200,
    "School Shoes": 1800,
    "Running Shoes": 5200,
    "Slippers": 800
}

st.header("🛒 Select Product")

product = st.selectbox(
    "Product",
    list(products.keys())
)

price = products[product]

st.write("Price: Rs", price)

quantity = st.number_input(
    "Quantity",
    min_value=1,
    value=1,
    step=1
)

st.header("👤 Customer Information")

name = st.text_input("Customer Name")
age = st.number_input(
    "Customer Age",
    min_value=1,
    max_value=120,
    value=18
)

phone = st.text_input("Phone Number")

payment = st.selectbox(
    "Payment Method",
    [
        "Cash",
        "Card",
        "Mobile Wallet",
        "Cash on Delivery"
    ]
)

# Total
total = price * quantity

st.subheader("💰 Bill")

st.write("Product:", product)
st.write("Price: Rs", price)
st.write("Quantity:", quantity)
st.write("Total: Rs", total)

if st.button("Generate Bill"):

    if name == "":
        st.error("Please enter customer name.")

    else:
        st.success("Bill generated successfully! ✅")

        st.write("### 🧾 Receipt")
        st.write("Shop:", "Saim Shoe Shop")
        st.write("Customer:", name)
        st.write("Age:", age)
        st.write("Phone:", phone)
        st.write("Product:", product)
        st.write("Quantity:", quantity)
        st.write("Payment:", payment)
        st.write("Total: Rs", total)

        st.info("Thank you for shopping with Saim Shoe Shop! 👞")
