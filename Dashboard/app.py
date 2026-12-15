
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import re

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------
st.set_page_config(
    page_title="Amazon Analytics",
    page_icon="📦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------
st.markdown("""
<style>
[data-testid="stAppViewContainer"] {
    background: linear-gradient(135deg, #101820, #172534);
}

[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    padding-top: 1rem;
    padding-bottom: 0.5rem;
}

[data-testid="stSidebar"] {
    background-color: #18232f;
}

h1, h2, h3 {
    color: #ffffff !important;
}

.metric-card {
    background: linear-gradient(135deg, #25374a, #172534);
    padding: 16px;
    border-radius: 15px;
    border: 1px solid #354b60;
    text-align: center;
    box-shadow: 0px 4px 15px rgba(0,0,0,0.3);
    min-height: 110px;
}

.metric-title {
    color: #b8c7d9;
    font-size: 14px;
    font-weight: 600;
}

.metric-value {
    color: #ff9900;
    font-size: 26px;
    font-weight: 800;
    margin-top: 6px;
}

.metric-sub {
    color: #93a4b8;
    font-size: 12px;
}

.section-title {
    color: #ff9900;
    font-size: 19px;
    font-weight: 700;
    margin-bottom: 4px;
}

div[data-testid="stPlotlyChart"] {
    background: #192736;
    border: 1px solid #30465a;
    border-radius: 14px;
    padding: 5px;
}

.stButton>button {
    background-color: #ff9900;
    color: black;
    font-weight: bold;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# HEADER
# --------------------------------------------------
st.markdown("""
<div style="background:linear-gradient(90deg,#18232f,#263d52);
padding:15px 20px;border-radius:15px;border:1px solid #40556b;">

<span style="font-size:32px;font-weight:900;color:white;">
amazon
</span>

<span style="font-size:30px;color:#ff9900;font-weight:bold;">
⌣
</span>

<span style="font-size:22px;color:#d9e3ef;margin-left:20px;">
PRODUCT INTELLIGENCE DASHBOARD
</span>

<div style="color:#9fb2c7;font-size:13px;margin-top:5px;">
Product analytics • Pricing • Customer ratings • Category insights
</div>
</div>
""", unsafe_allow_html=True)

st.write("")


# --------------------------------------------------
# FILE UPLOAD
# --------------------------------------------------
st.sidebar.markdown("## 📂 Data Center")

uploaded_file = st.sidebar.file_uploader(
    "Upload your Amazon dataset",
    type=["csv", "xlsx"]
)

if uploaded_file is not None:
    try:
        if uploaded_file.name.lower().endswith(".csv"):
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)
    except Exception as e:
        st.error(f"Error reading file: {e}")
        st.stop()
else:
    try:
        df = pd.read_csv("amazon.csv")
    except FileNotFoundError:
        st.warning("Upload your Amazon CSV or Excel file from the sidebar.")
        st.stop()


# --------------------------------------------------
# DATA CLEANING
# --------------------------------------------------
df.columns = df.columns.str.strip()

required_columns = [
    "product_name",
    "category",
    "discounted_price",
    "actual_price",
    "discount_percentage",
    "rating",
    "rating_count"
]

missing = [c for c in required_columns if c not in df.columns]

if missing:
    st.error("Missing columns: " + ", ".join(missing))
    st.stop()


def clean_number(value):
    if pd.isna(value):
        return 0

    value = str(value)
    value = value.replace(",", "")
    value = value.replace("₹", "")
    value = value.replace("$", "")
    value = value.replace("%", "")
    value = value.replace("Rs.", "")
    value = value.replace("Rs", "")
    value = value.strip()

    try:
        return float(value)
    except:
        return 0


for col in [
    "discounted_price",
    "actual_price",
    "discount_percentage",
    "rating",
    "rating_count"
]:
    df[col] = df[col].apply(clean_number)

df["category"] = df["category"].fillna("Unknown").astype(str)

df["product_name"] = df["product_name"].fillna("Unknown Product")

# Extract main category from multi-level category strings
df["main_category"] = df["category"].apply(
    lambda x: x.split("|")[0].strip()
)

# Shorten product names for charts
df["short_name"] = df["product_name"].astype(str).apply(
    lambda x: x[:40] + "..." if len(x) > 40 else x
)

# Create price saving column
df["price_saving"] = df["actual_price"] - df["discounted_price"]


# --------------------------------------------------
# SIDEBAR FILTERS
# --------------------------------------------------
st.sidebar.markdown("## 🎛️ Dashboard Filters")

categories = sorted(df["main_category"].unique().tolist())

selected_categories = st.sidebar.multiselect(
    "Select Categories",
    categories,
    default=categories
)

min_rating = st.sidebar.slider(
    "Minimum Rating",
    0.0, 5.0, 0.0, 0.1
)

min_discount = st.sidebar.slider(
    "Minimum Discount %",
    0.0, 100.0, 0.0, 1.0
)

filtered_df = df[
    (df["main_category"].isin(selected_categories)) &
    (df["rating"] >= min_rating) &
    (df["discount_percentage"] >= min_discount)
].copy()

if filtered_df.empty:
    st.warning("No products match the selected filters.")
    st.stop()


# --------------------------------------------------
# KPI CALCULATIONS
# --------------------------------------------------
total_products = len(filtered_df)

avg_rating = filtered_df["rating"].mean()

avg_discount = filtered_df["discount_percentage"].mean()

avg_price = filtered_df["discounted_price"].mean()

total_savings = filtered_df["price_saving"].sum()


# --------------------------------------------------
# KPI CARDS
# --------------------------------------------------
st.markdown("### 📊 Executive Overview")

k1, k2, k3, k4 = st.columns(4)

def create_card(col, title, value, subtitle):
    col.markdown(f"""
    <div class="metric-card">
        <div class="metric-title">{title}</div>
        <div class="metric-value">{value}</div>
        <div class="metric-sub">{subtitle}</div>
    </div>
    """, unsafe_allow_html=True)

create_card(
    k1, "📦 TOTAL PRODUCTS",
    f"{total_products:,}",
    "Products in filtered dataset"
)

create_card(
    k2, "⭐ AVG RATING",
    f"{avg_rating:.2f}/5",
    "Customer product rating"
)

create_card(
    k3, "🏷️ AVG DISCOUNT",
    f"{avg_discount:.1f}%",
    "Average discount offered"
)

create_card(
    k4, "💰 AVG PRICE",
    f"₹{avg_price:,.0f}",
    "Average selling price"
)

st.write("")


# --------------------------------------------------
# CHART SETTINGS
# --------------------------------------------------
chart_template = "plotly_dark"

chart_config = {
    "displayModeBar": False
}


# --------------------------------------------------
# CHART 1 - CATEGORY BAR CHART
# --------------------------------------------------
st.markdown(
    '<div class="section-title">📊 Category Performance</div>',
    unsafe_allow_html=True
)

cat_counts = filtered_df["main_category"].value_counts().head(10).reset_index()
cat_counts.columns = ["Category", "Products"]

fig1 = px.bar(
    cat_counts,
    x="Products",
    y="Category",
    orientation="h",
    color="Products",
    color_continuous_scale="Oranges",
    text="Products",
    template=chart_template
)

fig1.update_layout(
    height=300,
    margin=dict(l=10, r=10, t=20, b=10),
    coloraxis_showscale=False,
    yaxis=dict(autorange="reversed"),
    font=dict(size=11),
)

fig1.update_traces(
    textposition="outside",
    marker_line_width=0
)


# --------------------------------------------------
# CHART 2 - DONUT CHART
# --------------------------------------------------
cat_pie = filtered_df["main_category"].value_counts().reset_index()
cat_pie.columns = ["Category", "Count"]

fig2 = px.pie(
    cat_pie,
    names="Category",
    values="Count",
    hole=0.55,
    template=chart_template,
    color_discrete_sequence=px.colors.qualitative.Bold
)

fig2.update_traces(
    textposition="inside",
    textinfo="percent",
    hole=0.55
)

fig2.update_layout(
    height=300,
    margin=dict(l=5, r=5, t=20, b=5),
    legend=dict(font=dict(size=9))
)


# --------------------------------------------------
# CHART 3 - PRICE COMPARISON
# --------------------------------------------------
price_cat = filtered_df.groupby("main_category").agg(
    Actual=("actual_price", "mean"),
    Discounted=("discounted_price", "mean")
).reset_index().sort_values("Actual", ascending=False).head(10)

fig3 = go.Figure()

fig3.add_trace(go.Bar(
    x=price_cat["main_category"],
    y=price_cat["Actual"],
    name="Actual Price",
    marker_color="#8B9DFF"
))

fig3.add_trace(go.Bar(
    x=price_cat["main_category"],
    y=price_cat["Discounted"],
    name="Discounted Price",
    marker_color="#FF9900"
))

fig3.update_layout(
    barmode="group",
    template=chart_template,
    height=300,
    margin=dict(l=10, r=10, t=20, b=60),
    legend=dict(font=dict(size=10)),
    xaxis_tickangle=-35
)


# --------------------------------------------------
# CHART 4 - RATING DISTRIBUTION
# --------------------------------------------------
rating_data = filtered_df.copy()

fig4 = px.histogram(
    rating_data,
    x="rating",
    nbins=20,
    color_discrete_sequence=["#00CC96"],
    template=chart_template
)

fig4.update_layout(
    height=300,
    margin=dict(l=10, r=10, t=20, b=10),
    xaxis_title="Product Rating",
    yaxis_title="Number of Products"
)


# --------------------------------------------------
# CHART 5 - DISCOUNT VS RATING
# --------------------------------------------------
fig5 = px.scatter(
    filtered_df,
    x="discount_percentage",
    y="rating",
    size="rating_count",
    color="main_category",
    hover_name="product_name",
    hover_data=["discounted_price", "actual_price"],
    template=chart_template,
    color_discrete_sequence=px.colors.qualitative.Bold
)

fig5.update_layout(
    height=300,
    margin=dict(l=10, r=10, t=20, b=10),
    xaxis_title="Discount %",
    yaxis_title="Rating"
)


# --------------------------------------------------
# CHART 6 - TREEMAP
# --------------------------------------------------
tree_data = filtered_df.groupby("main_category").agg(
    Products=("product_name", "count"),
    AvgPrice=("discounted_price", "mean")
).reset_index()

fig6 = px.treemap(
    tree_data,
    path=["main_category"],
    values="Products",
    color="AvgPrice",
    color_continuous_scale="Plasma",
    template=chart_template
)

fig6.update_layout(
    height=300,
    margin=dict(l=5, r=5, t=20, b=5)
)


# --------------------------------------------------
# DISPLAY CHARTS - 3 COLUMNS
# --------------------------------------------------
row1 = st.columns(3)

with row1[0]:
    st.markdown("#### 🏆 Top Categories")
    st.plotly_chart(
        fig1,
        use_container_width=True,
        config=chart_config
    )

with row1[1]:
    st.markdown("#### 🍩 Category Share")
    st.plotly_chart(
        fig2,
        use_container_width=True,
        config=chart_config
    )

with row1[2]:
    st.markdown("#### 💸 Price Comparison")
    st.plotly_chart(
        fig3,
        use_container_width=True,
        config=chart_config
    )

row2 = st.columns(3)

with row2[0]:
    st.markdown("#### ⭐ Rating Distribution")
    st.plotly_chart(
        fig4,
        use_container_width=True,
        config=chart_config
    )

with row2[1]:
    st.markdown("#### 🎯 Discount vs Rating")
    st.plotly_chart(
        fig5,
        use_container_width=True,
        config=chart_config
    )

with row2[2]:
    st.markdown("#### 🧩 Category Treemap")
    st.plotly_chart(
        fig6,
        use_container_width=True,
        config=chart_config
    )


# --------------------------------------------------
# TOP PRODUCTS
# --------------------------------------------------
st.markdown("---")
st.markdown("### 🥇 Top Rated Products")

top_products = filtered_df.sort_values(
    ["rating", "rating_count"],
    ascending=False
).head(10)

display_columns = [
    "product_name",
    "main_category",
    "rating",
    "rating_count",
    "actual_price",
    "discounted_price",
    "discount_percentage"
]

st.dataframe(
    top_products[display_columns],
    use_container_width=True,
    hide_index=True
)


# --------------------------------------------------
# PRODUCT SEARCH
# --------------------------------------------------
st.markdown("### 🔎 Product Explorer")

search = st.text_input("Search for a product")

if search:
    search_df = filtered_df[
        filtered_df["product_name"].str.contains(
            search, case=False, na=False
        )
    ]

    st.dataframe(
        search_df[display_columns],
        use_container_width=True,
        hide_index=True
    )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------
st.markdown("""
<div style="text-align:center;color:#8195aa;padding:15px;">
Amazon Product Intelligence Dashboard | Built with Python, Streamlit & Plotly
</div>
""", unsafe_allow_html=True)

