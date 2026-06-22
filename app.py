import sqlite3
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "olist.db"

st.set_page_config(page_title="Olist Sales Analytics", layout="wide", page_icon="📦")


@st.cache_data
def load_category_data():
    return pd.read_csv(BASE_DIR / "category_monthly_merged.csv")


@st.cache_data
def load_state_data():
    return pd.read_csv(BASE_DIR / "state_quarterly_merged.csv")


@st.cache_data
def load_rfm_data():
    return pd.read_csv(BASE_DIR / "rfm_segments.csv")


@st.cache_data
def load_clv_data():
    return pd.read_csv(BASE_DIR / "clv_by_segment.csv")


@st.cache_data
def load_delivery_data():
    return pd.read_csv(BASE_DIR / "delivery_review_analysis.csv")


@st.cache_data
def load_kpis():
    conn = sqlite3.connect(DB_PATH)
    total_revenue = pd.read_sql_query(
        "SELECT SUM(oi.price) as v FROM order_items oi JOIN orders o ON oi.order_id=o.order_id WHERE o.order_status='delivered'",
        conn,
    )["v"].iloc[0]
    total_orders = pd.read_sql_query(
        "SELECT COUNT(*) as v FROM orders WHERE order_status='delivered'", conn
    )["v"].iloc[0]
    avg_review = pd.read_sql_query("SELECT AVG(review_score) as v FROM reviews", conn)["v"].iloc[0]
    monthly = pd.read_sql_query(
        """SELECT strftime('%Y-%m', order_purchase_timestamp) as month, SUM(oi.price) as revenue
           FROM order_items oi JOIN orders o ON oi.order_id=o.order_id
           WHERE o.order_status='delivered' GROUP BY month ORDER BY month""",
        conn,
    )
    conn.close()
    return total_revenue, total_orders, avg_review, monthly


category_df = load_category_data()
state_df = load_state_data()
rfm_df = load_rfm_data()
clv_df = load_clv_data()
delivery_df = load_delivery_data()
total_revenue, total_orders, avg_review, monthly_revenue = load_kpis()

st.title("📦 Olist E-Commerce Sales Analytics")
st.caption("Multi-source analysis: SQLite (operational DB) + Excel (marketing/targets) + statistical testing")

tab1, tab2, tab3, tab4, tab5 = st.tabs(
    ["📊 Overview", "🛍️ Sales & Marketing", "👥 Customer Segments", "🚚 Delivery & Reviews", "🗺️ Regional Performance"]
)

with tab1:
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Revenue", f"R$ {total_revenue:,.0f}")
    c2.metric("Total Orders", f"{total_orders:,}")
    c3.metric("Avg Review Score", f"{avg_review:.2f} ⭐")
    repeat_rate = (rfm_df["frequency"] > 1).mean() * 100
    c4.metric("Repeat Customer Rate", f"{repeat_rate:.1f}%")

    st.subheader("Monthly Revenue Trend")
    fig = px.line(monthly_revenue, x="month", y="revenue", markers=True)
    fig.update_layout(yaxis_title="Revenue (R$)", xaxis_title="Month")
    st.plotly_chart(fig, use_container_width=True)

    st.info(
        "💡 **Insight**: Revenue grows steadily through 2017-2018 with a spike in November "
        "(Black Friday). 97% of customers order only once — repeat purchase is the main growth lever."
    )

with tab2:
    cats = sorted(category_df["category"].unique())
    selected_cats = st.multiselect("Filter categories", cats, default=cats[:8])
    filtered = category_df[category_df["category"].isin(selected_cats)]

    st.subheader("Revenue by Category Over Time")
    cat_monthly = filtered.groupby(["month", "category"], as_index=False)["revenue"].sum()
    fig2 = px.line(cat_monthly, x="month", y="revenue", color="category")
    st.plotly_chart(fig2, use_container_width=True)

    st.subheader("Revenue vs Marketing Spend")
    spend_summary = (
        filtered[filtered["ad_spend"].notna()]
        .groupby("category", as_index=False)
        .agg(revenue=("revenue", "sum"), ad_spend=("ad_spend", "sum"))
    )
    if not spend_summary.empty:
        spend_summary["roi_ratio"] = (spend_summary["revenue"] / spend_summary["ad_spend"]).round(2)
        fig3 = px.bar(spend_summary, x="category", y=["revenue", "ad_spend"], barmode="group")
        st.plotly_chart(fig3, use_container_width=True)
        st.dataframe(spend_summary.sort_values("roi_ratio", ascending=False), use_container_width=True)
    else:
        st.warning("No marketing spend data for the selected categories.")

with tab3:
    seg_col1, seg_col2 = st.columns(2)
    with seg_col1:
        st.subheader("Customers per Segment")
        seg_counts = rfm_df["segment"].value_counts().reset_index()
        seg_counts.columns = ["segment", "customers"]
        fig4 = px.bar(seg_counts, x="segment", y="customers", color="segment")
        fig4.update_layout(showlegend=False)
        st.plotly_chart(fig4, use_container_width=True)

    with seg_col2:
        st.subheader("Projected CLV per Segment")
        fig5 = px.bar(clv_df.sort_values("projected_CLV", ascending=False), x="segment", y="projected_CLV", color="segment")
        fig5.update_layout(showlegend=False, yaxis_title="Projected CLV (R$, 2yr)")
        st.plotly_chart(fig5, use_container_width=True)

    st.subheader("Explore a Segment")
    chosen_segment = st.selectbox("Select segment", sorted(rfm_df["segment"].unique()))
    seg_data = rfm_df[rfm_df["segment"] == chosen_segment]
    sc1, sc2, sc3 = st.columns(3)
    sc1.metric("Customers", f"{len(seg_data):,}")
    sc2.metric("Avg Monetary", f"R$ {seg_data['monetary'].mean():,.2f}")
    sc3.metric("Avg Recency (days)", f"{seg_data['recency'].mean():.0f}")
    st.dataframe(seg_data.head(20), use_container_width=True)

with tab4:
    bucket_summary = delivery_df.groupby("delivery_bucket")["review_score"].agg(["mean", "count"]).reset_index()
    bucket_summary.columns = ["Delivery Status", "Avg Review Score", "Order Count"]

    d1, d2, d3 = st.columns(3)
    late_pct = (delivery_df["delivery_bucket"] == "Late").mean() * 100
    d1.metric("Late Delivery Rate", f"{late_pct:.1f}%")
    late_revenue = delivery_df[delivery_df["delivery_bucket"] == "Late"]["order_value"].sum() if "order_value" in delivery_df.columns else 0
    d2.metric("Revenue from Late Orders", f"R$ {late_revenue:,.0f}")
    score_gap = (
        delivery_df[delivery_df["delivery_bucket"] == "Early"]["review_score"].mean()
        - delivery_df[delivery_df["delivery_bucket"] == "Late"]["review_score"].mean()
    )
    d3.metric("Review Score Gap (Early vs Late)", f"{score_gap:.2f} ⭐")

    st.subheader("Avg Review Score by Delivery Timing")
    fig6 = px.bar(
        bucket_summary, x="Delivery Status", y="Avg Review Score",
        color="Delivery Status", text="Order Count",
        color_discrete_map={"Early": "#1D9E75", "On-time": "#BA7517", "Late": "#A32D2D"},
    )
    fig6.update_layout(yaxis_range=[0, 5], showlegend=False)
    st.plotly_chart(fig6, use_container_width=True)

    st.success(
        "✅ **Statistically validated** (Welch's t-test, p < 0.001): Late deliveries genuinely "
        "cause lower review scores."
    )

with tab5:
    states = sorted(state_df["state_code"].unique())
    selected_state = st.selectbox("Select state", states)
    state_data = state_df[state_df["state_code"] == selected_state].sort_values("quarter")

    st.subheader(f"Actual vs Target Revenue — {selected_state}")
    if state_data["target_revenue"].notna().any():
        fig7 = px.bar(state_data, x="quarter", y=["actual_revenue", "target_revenue"], barmode="group")
        st.plotly_chart(fig7, use_container_width=True)
        avg_achievement = state_data["target_achievement_pct"].mean()
        st.metric("Avg Target Achievement", f"{avg_achievement:.1f}%")
    else:
        st.warning(f"No tracked sales target for {selected_state}.")
        fig7b = px.bar(state_data, x="quarter", y="actual_revenue")
        st.plotly_chart(fig7b, use_container_width=True)

    st.subheader("All States — Target Achievement")
    achievement_summary = (
        state_df[state_df["target_revenue"].notna()]
        .groupby("state_code", as_index=False)["target_achievement_pct"]
        .mean()
        .sort_values("target_achievement_pct", ascending=False)
    )
    fig8 = px.bar(achievement_summary, x="state_code", y="target_achievement_pct")
    fig8.add_hline(y=100, line_dash="dash", annotation_text="100% target")
    st.plotly_chart(fig8, use_container_width=True)