import streamlit as st
from datetime import datetime

st.set_page_config(
    page_title="Saim Shoe POS",
    page_icon="👟",
    layout="wide"
)

# =========================
# TEMPORARY DEMO PRODUCTS
# =========================

products = [
    {
        "id": 1,
        "name": "Classic Leather Shoes",
        "category": "Formal",
        "brand": "Saim Collection",
        "size": "40-44",
        "color": "Black",
        "price": 4500,
        "stock": 18
    },
    {
        "id": 2,
        "name": "Premium Sneakers",
        "category": "Sneakers",
        "brand": "Urban Step",
        "size": "39-44",
        "color": "White",
        "price": 3200,
        "stock": 25
    },
    {
        "id": 3,
        "name": "Running Shoes",
        "category": "Sports",
        "brand": "SpeedX",
        "size": "40-45",
        "color": "Blue",
        "price": 5200,
        "stock": 12
    },
    {
        "id": 4,
        "name": "School Shoes",
        "category": "School",
        "brand": "SchoolPro",
        "size": "35-42",
        "color": "Black",
        "price": 1800,
        "stock": 30
    },
    {
        "id": 5,
        "name": "Premium Sandals",
        "category": "Sandals",
        "brand": "ComfortWalk",
        "size": "39-44",
        "color": "Brown",
        "price": 2200,
        "stock": 20
    },
    {
        "id": 6,
        "name": "Casual Slippers",
        "category": "Slippers",
        "brand": "SoftStep",
        "size": "39-45",
        "color": "Black",
        "price": 800,
        "stock": 40
    },
]

# Create 100 temporary demo products
while len(products) < 100:
    i = len(products) + 1

    products.append({
        "id": i,
        "name": f"Demo Shoe Model {i}",
        "category": ["Formal", "Sneakers", "Sports", "Sandals", "Slippers"][i % 5],
        "brand": ["Saim Collection", "Urban Step", "SpeedX", "ComfortWalk"][i % 4],
        "size": "39-44",
        "color": ["Black", "White", "Brown", "Blue"][i % 4],
        "price": 1500 + (i * 75),
        "stock": 10 + (i % 30)
    })

# =========================
# SESSION STATE
# =========================

if "cart" not in st.session_state:
    st.session_state.cart = []

if "sales" not in st.session_state:
    st.session_state.sales = []

if "role" not in st.session_state:
    st.session_state.role = "Admin"

# =========================
# SIDEBAR
# =========================

st.sidebar.title("👟 Saim Shoe POS")

role = st.sidebar.selectbox(
    "Login As",
    ["Admin", "Seller / Cashier"]
)

st.session_state.role = role

if role == "Admin":
    menu = st.sidebar.radio(
        "Menu",
        [
            "Dashboard",
            "New Sale",
            "Products",
            "Customers",
            "Sales",
            "Reports",
            "Settings"
        ]
    )
else:
    menu = st.sidebar.radio(
        "Menu",
        [
            "New Sale",
            "Products",
            "Sales"
        ]
    )

# =========================
# DASHBOARD
# =========================

if menu == "Dashboard":

    st.title("📊 Admin Dashboard")
    st.caption("Temporary Demo Mode")

    total_products = len(products)
    low_stock = len([p for p in products if p["stock"] <= 10])
    total_sales = sum(s["total"] for s in st.session_state.sales)
    total_orders = len(st.session_state.sales)

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Products", total_products)
    col2.metric("Low Stock", low_stock)
    col3.metric("Orders", total_orders)
    col4.metric("Sales", f"Rs {total_sales:,}")

    st.divider()

    st.subheader("📈 Recent Sales")

    if st.session_state.sales:

        for sale in reversed(st.session_state.sales[-10:]):
            st.write(
                f"**{sale['customer']}** — "
                f"{sale['product']} — "
                f"Rs {sale['total']:,}"
            )

    else:
        st.info("No sales yet.")

# =========================
# NEW SALE
# =========================

elif menu == "New Sale":

    st.title("🛒 New Sale")

    search = st.text_input(
        "🔎 Search Product",
        placeholder="Search shoe..."
    )

    filtered = products

    if search:
        filtered = [
            p for p in products
            if search.lower() in p["name"].lower()
        ]

    product_names = [p["name"] for p in filtered]

    if not product_names:
        st.warning("Product not found.")
        st.stop()

    selected_name = st.selectbox(
        "Select Product",
        product_names
    )

    product = next(
        p for p in products
        if p["name"] == selected_name
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.info(f"**Brand:** {product['brand']}")

    with col2:
        st.info(f"**Category:** {product['category']}")

    with col3:
        st.info(f"**Stock:** {product['stock']}")

    st.write(f"### 💰 Price: Rs {product['price']:,}")

    quantity = st.number_input(
        "Quantity",
        min_value=1,
        max_value=max(1, product["stock"]),
        value=1
    )

    discount = st.number_input(
        "Discount (Rs)",
        min_value=0,
        value=0
    )

    st.subheader("👤 Customer")

    customer = st.text_input("Customer Name")

    phone = st.text_input("Phone Number")

    payment = st.selectbox(
        "Payment Method",
        [
            "Cash",
            "Card",
            "JazzCash",
            "EasyPaisa",
            "Bank Transfer"
        ]
    )

    subtotal = product["price"] * quantity
    total = max(0, subtotal - discount)

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        st.write(f"Subtotal: **Rs {subtotal:,}**")
        st.write(f"Discount: **Rs {discount:,}**")

    with col2:
        st.subheader(f"Total: Rs {total:,}")

    if st.button(
        "🧾 Generate Bill",
        use_container_width=True
    ):

        if not customer.strip():
            st.error("Please enter customer name.")

        else:

            sale = {
                "date": datetime.now().strftime(
                    "%Y-%m-%d %H:%M"
                ),
                "customer": customer,
                "phone": phone,
                "product": product["name"],
                "quantity": quantity,
                "payment": payment,
                "total": total
            }

            st.session_state.sales.append(sale)

            st.success(
                "✅ Bill generated successfully!"
            )

            st.divider()

            st.subheader("🧾 Receipt")

            st.write("### 👟 Saim Shoe Shop")

            st.write(f"**Date:** {sale['date']}")
            st.write(f"**Customer:** {customer}")
            st.write(f"**Phone:** {phone}")
            st.write(f"**Product:** {product['name']}")
            st.write(f"**Quantity:** {quantity}")
            st.write(f"**Payment:** {payment}")

            st.divider()

            st.subheader(
                f"💰 Total: Rs {total:,}"
            )

            st.success(
                "Thank you for shopping with Saim Shoe Shop! 👟"
            )

# =========================
# PRODUCTS
# =========================

elif menu == "Products":

    st.title("📦 Product Inventory")

    search = st.text_input(
        "Search products"
    )

    display_products = products

    if search:
        display_products = [
            p for p in products
            if search.lower() in p["name"].lower()
            or search.lower() in p["brand"].lower()
            or search.lower() in p["category"].lower()
        ]

    for p in display_products:

        with st.expander(
            f"👟 {p['name']} — Rs {p['price']:,}"
        ):

            col1, col2, col3, col4 = st.columns(4)

            col1.write(f"**Brand:** {p['brand']}")
            col2.write(f"**Category:** {p['category']}")
            col3.write(f"**Size:** {p['size']}")
            col4.write(f"**Stock:** {p['stock']}")

# =========================
# SALES
# =========================

elif menu == "Sales":

    st.title("💰 Sales History")

    if not st.session_state.sales:

        st.info("No sales recorded yet.")

    else:

        for sale in reversed(
            st.session_state.sales
        ):

            st.markdown(
                f"""
                ### 🧾 {sale['customer']}
                **Product:** {sale['product']}  
                **Quantity:** {sale['quantity']}  
                **Payment:** {sale['payment']}  
                **Date:** {sale['date']}  
                **Total:** Rs {sale['total']:,}
                """
            )

            st.divider()

# =========================
# CUSTOMERS
# =========================

elif menu == "Customers":

    st.title("👥 Customers")

    customers = {}

    for sale in st.session_state.sales:

        customers[sale["customer"]] = sale["phone"]

    if not customers:

        st.info("No customers yet.")

    else:

        for name, phone in customers.items():

            st.write(
                f"👤 **{name}** — {phone}"
            )

# =========================
# REPORTS
# =========================

elif menu == "Reports":

    st.title("📊 Reports")

    total_sales = sum(
        s["total"]
        for s in st.session_state.sales
    )

    orders = len(
        st.session_state.sales
    )

    st.metric(
        "Total Revenue",
        f"Rs {total_sales:,}"
    )

    st.metric(
        "Total Orders",
        orders
    )

    if orders:

        average = total_sales / orders

        st.metric(
            "Average Order Value",
            f"Rs {average:,.0f}"
        )

# =========================
# SETTINGS
# =========================

elif menu == "Settings":

    st.title("⚙️ Settings")

    st.text_input(
        "Shop Name",
        "Saim Shoe Shop"
    )

    st.text_input(
        "Currency",
        "PKR / Rs"
    )

    st.selectbox(
        "Receipt Size",
        ["80mm", "58mm", "A4"]
    )

    st.success(
        "Settings are temporary in this demo."
    )
