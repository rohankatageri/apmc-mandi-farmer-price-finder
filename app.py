import sqlite3
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="APMC Farmer Price Finder", page_icon="🌾", layout="wide"
)

# Hide top toolbar, Fork icon, and footer
st.markdown(
    """
    <style>
    [data-testid="stToolbar"] {display: none !important;}
    header[data-testid="stHeader"] {display: none !important;}
    #MainMenu {visibility: hidden !important;}
    footer {visibility: hidden !important;}
    </style>
    """,
    unsafe_allow_html=True,
)

# 1. Load data from SQLite database using SQL
conn = sqlite3.connect("apmc.db")
df = pd.read_sql_query("SELECT * FROM daily_prices", conn)
conn.close()

latest_date = df["record_date"].max()
df_today = df[df["record_date"] == latest_date].copy()

# 2. Header
st.title("🌾 APMC Farmer Mandi Price Finder")
st.caption(
    "Find the highest-paying APMC mandi across India • Updated:"
    f" **{latest_date}**"
)

# 3. Top Filter Bar (State, District, Vegetable)
c1, c2, c3 = st.columns(3)
with c1:
  states = sorted(df_today["state"].unique())
  default_idx = states.index("Karnataka") if "Karnataka" in states else 0
  selected_state = st.selectbox("Select State", states, index=default_idx)

state_df = df_today[df_today["state"] == selected_state]

with c2:
  districts = ["All Districts"] + sorted(state_df["district"].unique())
  selected_district = st.selectbox("Select District", districts)

with c3:
  vegetables = sorted(state_df["commodity"].unique())
  selected_veg = st.selectbox("Select Vegetable", vegetables)

# 4. Filter Today's Prices & 7-Day Trend
if selected_district == "All Districts":
  filtered = state_df[state_df["commodity"] == selected_veg].copy()
  week_df = df[
      (df["state"] == selected_state) & (df["commodity"] == selected_veg)
  ].copy()
else:
  filtered = state_df[
      (state_df["district"] == selected_district)
      & (state_df["commodity"] == selected_veg)
  ].copy()
  week_df = df[
      (df["state"] == selected_state)
      & (df["district"] == selected_district)
      & (df["commodity"] == selected_veg)
  ].copy()

# 5. Rank Highest-Paying Mandi First (Farmer Mode)
filtered = filtered.sort_values(by="modal_price", ascending=False).reset_index(
    drop=True
)
best_market = filtered.at[0, "market"]
best_district = filtered.at[0, "district"]
best_price = float(filtered.at[0, "modal_price"])
avg_price = float(filtered["modal_price"].mean())
extra_gain = max(0.0, best_price - avg_price)

st.success(
    f"🏆 **Highest Selling Price Today ({selected_veg}):** **₹{best_price:.2f}"
    f" / kg** at **{best_market}** ({best_district}) — Earn"
    f" **+₹{extra_gain:.2f}/kg more** than average!"
)

# 6. Side-by-Side Display: Ranked Mandis (Left) & 7-Day Trend + Profit Calculator (Right)
left_col, right_col = st.columns([1.2, 1])

with left_col:
  st.subheader("📋 APMC Mandis (Highest to Lowest Price)")
  table = filtered[
      ["market", "district", "min_price", "max_price", "modal_price"]
  ].copy()
  table.columns = [
      "APMC Market",
      "District",
      "Min (₹/kg)",
      "Max (₹/kg)",
      "Modal Rate (₹/kg)",
  ]
  table["Modal (₹/Quintal)"] = (table["Modal Rate (₹/kg)"] * 100).astype(int)
  table.index = range(1, len(table) + 1)
  st.dataframe(table, use_container_width=True)

with right_col:
  st.subheader("📈 7-Day Price Trend")
  top_markets = filtered["market"].head(4).tolist()
  chart_data = week_df[week_df["market"].isin(top_markets)].pivot_table(
      index="record_date", columns="market", values="modal_price", aggfunc="mean"
  )
  st.line_chart(chart_data, height=230)

  w_low = float(week_df["modal_price"].min())
  w_avg = float(week_df["modal_price"].mean())
  w_high = float(week_df["modal_price"].max())
  m1, m2, m3 = st.columns(3)
  m1.metric("7-Day Low", f"₹{w_low:.2f}/kg")
  m2.metric("7-Day Avg", f"₹{w_avg:.2f}/kg")
  m3.metric("7-Day High", f"₹{w_high:.2f}/kg")

  with st.expander("🚚 Net Profit After Transport Calculator", expanded=True):
    q_col, t_col = st.columns(2)
    qty_qtl = q_col.number_input("Quantity (Quintals)", min_value=1, value=10)
    transport = t_col.number_input(
        "Transport Cost (₹)", min_value=0, value=800, step=100
    )

    net_extra = (extra_gain * qty_qtl * 100) - transport
    if net_extra >= 0:
      st.info(
          f"💰 **Net Extra Gain:** **+₹{net_extra:,.0f}** after ₹{transport:,}"
          " transport cost!"
      )
    else:
      st.warning(
          f"⚠️ Transport cost exceeds extra gain by **₹{abs(net_extra):,.0f}**."
          " Consider a closer APMC."
      )

