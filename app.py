from pathlib import Path
import json

import pandas as pd
import plotly.express as px
import streamlit as st

# Configure the Streamlit page title, icon, and layout.
st.set_page_config(page_title="London Airbnb Analytics", page_icon="🏠", layout="wide")

# Dashboard presentation
st.markdown("""
<style>
/* Explicit surface colours, even if browser retains dark mode */
.stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"], [data-testid="stHeader"] {background-color:#F1F5F9 !important; color:#14283F !important;}
[data-testid="stMain"] :is(h1,h2,h3,h4,p,label,small) {color:#14283F;}
[data-testid="stSidebar"] {background-color:#14283F !important; color:#F1F5F9 !important;}
[data-testid="stSidebar"] :is(h1,h2,h3,p,label,small,summary) {color:#F1F5F9 !important;}
[data-testid="stSidebar"] [role="checkbox"][aria-checked="true"], [data-testid="stSidebar"] [data-baseweb="checkbox"] input:checked + div {background:#0F766E !important; border-color:#0F766E !important;}
[data-testid="stSidebar"] input {background:#14283F !important;}
[data-testid="stMain"] [data-testid="stSegmentedControl"] button {background:#FFFFFF !important; color:#14283F !important; border-color:#CBD5E1 !important;}
[data-testid="stMain"] [data-testid="stSegmentedControl"] button[aria-pressed="true"] {background:#0F766E !important; color:white !important; border-color:#0F766E !important;}
[data-testid="stMain"] [data-testid="stSegmentedControl"] button[aria-pressed="true"] p {color:white !important;}
/* Layout and typography */
[data-testid="stMainBlockContainer"], .block-container {padding-top: 2rem; padding-bottom: 2rem; max-width: 1500px;}
[data-testid="stMain"] h1 {font-size: clamp(1.65rem, 2.5vw, 2.25rem); letter-spacing: -0.045em; line-height: 1.2; color: #14283F;}
[data-testid="stMain"] h2, [data-testid="stMain"] h3 {font-size: 1.25rem; letter-spacing: -0.025em; color: #14283F;}
[data-testid="stSidebar"] {border-right: 1px solid #334155;}
[data-testid="stSidebar"] h1 {font-size: 1.45rem; letter-spacing: .03em;}
[data-testid="stSidebar"] h3 {font-size: 1.05rem;}
[data-testid="stSidebar"] [data-testid="stExpander"] details {background: #1E344C; border: 1px solid #40566D; border-radius: 10px;}
[data-testid="stSidebar"] [data-testid="stExpander"] summary {background: #1E344C; color: #F1F5F9; border-radius: 10px;}
[data-testid="stSidebar"] [data-testid="stExpander"] summary:hover {background: #29445D;}
[data-testid="stSidebar"] [data-testid="stExpander"] p, [data-testid="stSidebar"] [data-testid="stExpander"] label {color: #F1F5F9 !important;}
[data-testid="stSidebar"] input {color: #F1F5F9 !important;}
[data-testid="stSidebar"] input::placeholder {color: #A9BED0;}
[data-testid="stSidebar"] [data-baseweb="input"], [data-testid="stSidebar"] [data-baseweb="base-input"] {background: #14283F;}
[data-testid="stSidebar"] [data-testid="stNumberInput"] button {background: #29445D; color: #F1F5F9;}
[data-testid="stMetric"] {background: #FFFFFF; padding: 16px 18px; border-radius: 12px; border: 1px solid #DCE5ED; border-top: 3px solid #0D9488; box-shadow: 0 3px 12px #14283F08; min-height: 100px;}
[data-testid="stMetricLabel"] p {font-size: .85rem; color: #526579;}
[data-testid="stMetricValue"] {font-size: clamp(1.35rem, 2.2vw, 2rem); color: #14283F;}
[data-testid="stPlotlyChart"] {background: white; border: 1px solid #DCE5ED; border-radius: 12px; padding: 8px;}
[data-testid="stMain"] [data-testid="stSegmentedControl"] button {border-radius: 7px; font-size: .82rem; padding: .45rem .65rem;}
[data-testid="stMain"] [data-testid="stSegmentedControl"] button[aria-pressed="true"] {background: #0F766E; color: white; border-color: #0F766E;}
[data-testid="stMain"] [data-testid="stSegmentedControl"] button[aria-pressed="true"] p {color: white;}
[data-testid="stMain"] [data-testid="stExpander"] details {background: white; border: 1px solid #DCE5ED; border-radius: 10px;}
.stDownloadButton button {background: #0F766E; color: white; border-radius: 8px; border: none;}
hr {border-color: #DCE5ED; margin: .75rem 0;}

/* Main navigation: scope to the navigation widget only. */
.st-key-main_navigation button,
[data-testid="stMain"] [data-testid="stSegmentedControl"] button,
[data-testid="stMain"] [data-testid="stButtonGroup"] button {
    background: #FFFFFF !important;
    color: #14283F !important;
    border: 1px solid #CBD5E1 !important;
    box-shadow: none !important;
    font-weight: 500;
}
.st-key-main_navigation button *,
[data-testid="stMain"] [data-testid="stButtonGroup"] button * {
    color: inherit !important;
}
.st-key-main_navigation button:hover,
[data-testid="stMain"] [data-testid="stButtonGroup"] button:hover {
    background: #E0F2F1 !important;
    color: #0F766E !important;
    border-color: #0D9488 !important;
}
.st-key-main_navigation button:is([aria-pressed="true"], [aria-selected="true"], [data-testid*="Active"], [data-testid*="Selected"]),
[data-testid="stMain"] [data-testid="stButtonGroup"] button:is([aria-pressed="true"], [aria-selected="true"], [data-testid*="Active"], [data-testid*="Selected"]) {
    background: #0F766E !important;
    color: #FFFFFF !important;
    border-color: #0F766E !important;
}
.st-key-main_navigation button:focus-visible,
[data-testid="stMain"] [data-testid="stButtonGroup"] button:focus-visible {
    outline: 2px solid #0D9488 !important;
    outline-offset: 2px;
    box-shadow: none !important;
}
</style>
""", unsafe_allow_html=True)

# Columns used in the correlation heatmap.
# Numerical columns used for the correlation heatmap.
NUMERIC_COLUMNS = [
    "price", "minimum_nights", "number_of_reviews", "reviews_per_month",
    "availability_365", "calculated_host_listings_count",
    "number_of_reviews_ltm", "latitude", "longitude",
]

# Cache the data-loading function to avoid reloading files unnecessarily.
@st.cache_data
# Load the cleaned Airbnb dataset and preprocessing summary.
def load_data():
    folder = Path(__file__).parent
    df = pd.read_csv(folder / "listings_cleaned.csv")
    df.columns = df.columns.str.strip()

    summary = {}
    summary_path = folder / "preprocessing_summary.json"
    if summary_path.exists():
        # Load the dataset and handle missing or invalid files.
        try:
            with open(summary_path, "r", encoding="utf-8") as file:
                summary = json.load(file)
        except Exception:
            summary = {}
    return df, summary

# Apply the dashboard dark theme to Plotly charts.
def dark_chart(fig, **layout):
    fig.update_layout(template="plotly_white", paper_bgcolor="#FFFFFF",
                      plot_bgcolor="#FFFFFF", font_color="#14283F", title_font_color="#14283F", legend_font_color="#14283F",
                      colorway=["#0D9488", "#2563EB", "#64748B", "#0891B2"], **layout)
    return fig


# Display the dashboard title and introduction.
st.sidebar.title("LONDON / STAYS")
st.sidebar.caption("AIRBNB ANALYTICS")
st.title("London Airbnb Analytics Dashboard")
st.write("Explore Airbnb listings, rental prices, neighbourhoods, hosts and availability across London.")
st.caption("London Airbnb Data Analysis | MSc Data Science")

# Load the dataset and handle missing or invalid files.
try:
    df, preprocessing_summary = load_data()
except FileNotFoundError:
    st.error("listings_cleaned.csv was not found.")
    st.info("Run the Colab preprocessing notebook and place the downloaded CSV in the same folder as app.py.")
    st.stop()
except Exception as error:
    st.error(f"Error loading cleaned dataset: {error}")
    st.stop()

# Check that the essential columns exist in the dataset.
required = ["id", "room_type", "neighbourhood", "price"]
missing = [col for col in required if col not in df.columns]
if missing:
    st.error(f"Missing required columns in cleaned CSV: {missing}")
    st.stop()


st.sidebar.subheader("Filters")
room_types = sorted(df["room_type"].dropna().unique().tolist())
areas = sorted(df["neighbourhood"].dropna().unique().tolist())
with st.sidebar.expander("Property types", expanded=True):
    rooms = [room for room in room_types if st.checkbox(room, value=True, key=f"room_{room}")]
with st.sidebar.expander("London neighbourhoods", expanded=False):
    search = st.text_input("Search neighbourhoods", placeholder="e.g. Camden")
    selected_areas = []
    for area in areas:
        key = f"area_{area}"
        # Keep selections even when the search hides a checkbox.
        saved_key = f"saved_{key}"
        if saved_key not in st.session_state:
            st.session_state[saved_key] = True
        if search.casefold() in area.casefold():
            st.session_state[saved_key] = st.checkbox(area, value=st.session_state[saved_key], key=key)
        if st.session_state[saved_key]:
            selected_areas.append(area)

# Apply the selected filters to create the dataset used by the dashboard.
filtered_df = df[df["room_type"].isin(rooms) & df["neighbourhood"].isin(selected_areas)].copy()


all_prices = df.loc[df["price"].notna() & (df["price"] > 0), "price"]
if not all_prices.empty:
    min_price = int(all_prices.min())
    max_price = int(all_prices.max())
    if min_price < max_price:
        with st.sidebar.expander("Nightly budget (£)", expanded=True):
            low = st.number_input("Minimum", min_value=min_price, max_value=max_price, value=min_price, step=1)
            high = st.number_input("Maximum", min_value=min_price, max_value=max_price, value=max_price, step=1)
            if low > high:
                st.warning("Minimum must not exceed maximum.")
                st.stop()
            price_range = (low, high)
        filtered_df = filtered_df[filtered_df["price"].isna()
                                  | filtered_df["price"].between(price_range[0], price_range[1])]

# Keep valid positive prices for price-related calculations and charts.
valid_prices = filtered_df[filtered_df["price"].notna() & (filtered_df["price"] > 0)]


# Calculate and display the main dashboard performance indicators.
st.subheader("Key Performance Indicators")
total_listings = len(filtered_df)
average_price = valid_prices["price"].mean() if not valid_prices.empty else None
average_reviews = filtered_df["number_of_reviews"].mean() if "number_of_reviews" in filtered_df.columns else None
average_availability = filtered_df["availability_365"].mean() if "availability_365" in filtered_df.columns else None

c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Listings", f"{total_listings:,}")
c2.metric("Average Price", f"£{average_price:,.2f}" if average_price is not None else "N/A")
c3.metric("Average Reviews",
          f"{average_reviews:.1f}" if average_reviews is not None and pd.notna(average_reviews) else "N/A")
c4.metric("Average Availability",
          f"{average_availability:.0f} days" if average_availability is not None and pd.notna(average_availability) else "N/A")

# Main dashboard navigation
sections = ["Property overview", "Prices", "Statistics", "Reviews and availability", "Hosts", "Map", "Data and notes"]
active_section = st.segmented_control("Analysis section", sections, default=sections[0], selection_mode="single", label_visibility="collapsed", key="main_navigation")
if active_section is None:
    active_section = sections[0]

# Analyse listing counts by room type and neighbourhood.
if active_section == "Property overview":
    st.subheader("🏘️ Property and Neighbourhood Analysis")
    left, right = st.columns(2)

    with left:
        room_data = filtered_df["room_type"].value_counts().reset_index()
        room_data.columns = ["Room Type", "Listings"]
        fig = px.pie(room_data, names="Room Type", values="Listings", hole=0.45,
                     title="Listings by Room Type",
                     color_discrete_sequence=["#0D9488", "#2563EB", "#CCFBF1", "#164E63"])
        st.plotly_chart(dark_chart(fig), theme=None, width="stretch")

    with right:
        area_data = (filtered_df.groupby("neighbourhood").size().reset_index(name="Listings")
                     .sort_values("Listings", ascending=False).head(10))
        fig = px.bar(area_data, x="Listings", y="neighbourhood", orientation="h",
                     title="Top 10 Neighbourhoods by Listings",
                     color_discrete_sequence=["#2563EB"])
        st.plotly_chart(dark_chart(fig, yaxis={"categoryorder": "total ascending"}), theme=None, width="stretch")

# Analyse Airbnb prices and compare neighbourhood prices.
if active_section == "Prices":
    st.subheader("💷 Airbnb Price Analysis")
    left, right = st.columns(2)

    with left:
        if not valid_prices.empty:
            fig = px.histogram(valid_prices, x="price", nbins=40,
                               title="Distribution of Airbnb Prices",
                               labels={"price": "Price (£)"},
                               color_discrete_sequence=["#2563EB"])
            st.plotly_chart(dark_chart(fig), theme=None, width="stretch")

    with right:
        if not valid_prices.empty:
            price_area = (valid_prices.groupby("neighbourhood")["price"].median().reset_index()
                          .sort_values("price", ascending=False).head(10))
            fig = px.bar(price_area, x="neighbourhood", y="price",
                         title="Top 10 Neighbourhoods by Median Price",
                         labels={"neighbourhood": "Neighbourhood", "price": "Median Price (£)"},
                         color_discrete_sequence=["#0D9488"])
            st.plotly_chart(dark_chart(fig), theme=None, width="stretch")

# Show statistical relationships and price distributions.
if active_section == "Statistics":
    st.subheader("📊 Statistical Analysis")
    left, right = st.columns(2)

    with left:
        heatmap_columns = [col for col in NUMERIC_COLUMNS if col in filtered_df.columns]
        correlation = filtered_df[heatmap_columns].corr(numeric_only=True)
        if not correlation.empty:
            fig = px.imshow(correlation, text_auto=".2f", aspect="auto",
                            title="Correlation Heatmap",
                            color_continuous_scale=["#14283F", "#0D9488", "#CCFBF1"],
                            labels={"color": "Correlation"})
            st.plotly_chart(dark_chart(fig), theme=None, width="stretch")
        else:
            st.info("Not enough numerical columns for a correlation heatmap.")

    with right:
        box_data = valid_prices.dropna(subset=["room_type", "price"])
        if not box_data.empty:
            fig = px.box(box_data, x="room_type", y="price", color="room_type",
                         points="outliers", title="Price Distribution by Room Type",
                         labels={"room_type": "Room Type", "price": "Price (£)"})
            st.plotly_chart(dark_chart(fig, showlegend=False), theme=None, width="stretch")
        else:
            st.info("No valid prices available for the boxplot.")

# Analyse reviews and listing availability.
if active_section == "Reviews and availability":
    st.subheader("⭐ Reviews and Availability")
    left, right = st.columns(2)

    with left:
        review_data = filtered_df.dropna(subset=["price", "number_of_reviews"])
        review_data = review_data[review_data["price"] > 0]
        if not review_data.empty:
            fig = px.scatter(review_data, x="price", y="number_of_reviews", color="room_type",
                             title="Price vs Number of Reviews",
                             labels={"price": "Price (£)", "number_of_reviews": "Number of Reviews"})
            st.plotly_chart(dark_chart(fig), theme=None, width="stretch")

    with right:
        if "availability_365" in filtered_df.columns:
            availability = filtered_df.groupby("room_type")["availability_365"].mean().reset_index()
            fig = px.bar(availability, x="room_type", y="availability_365",
                         title="Average Availability by Room Type",
                         labels={"room_type": "Room Type", "availability_365": "Available Days"},
                         color_discrete_sequence=["#2563EB"])
            st.plotly_chart(dark_chart(fig), theme=None, width="stretch")

# Identify hosts with the highest number of listings.
if active_section == "Hosts":
    st.subheader("👤 Host Analysis")
    if {"host_id", "host_name", "id"}.issubset(filtered_df.columns):
        host_data = (filtered_df.dropna(subset=["host_id"]).groupby("host_id")
                     .agg(Host_Name=("host_name", "first"), Total_Listings=("id", "count"))
                     .reset_index().sort_values("Total_Listings", ascending=False).head(10))
        if not host_data.empty:
            fig = px.bar(host_data, x="Host_Name", y="Total_Listings",
                         title="Top 10 Hosts by Number of Listings",
                         color_discrete_sequence=["#0D9488"])
            st.plotly_chart(dark_chart(fig), theme=None, width="stretch")
    else:
        st.info("Host columns are not available in this dataset.")

# Display Airbnb listing locations on a map.
if active_section == "Map":
    st.subheader("📍 Airbnb Listing Locations")
    if {"latitude", "longitude"}.issubset(filtered_df.columns):
        # Keep only points that fall inside Greater London.
        map_data = filtered_df.dropna(subset=["latitude", "longitude"])
        map_data = map_data[map_data["latitude"].between(51.2, 51.8)
                            & map_data["longitude"].between(-0.6, 0.4)]
        if not map_data.empty:
            st.caption(f"Showing a sample of up to 5,000 listings out of {len(map_data):,} mapped records.")
            sample = map_data[["latitude", "longitude"]].sample(n=min(5000, len(map_data)), random_state=42)
            st.map(sample, width="stretch")
        else:
            st.info("No location data available.")
    else:
        st.info("Latitude and longitude columns are not available.")

# Show data quality information, preprocessing decisions, and dataset preview.
if active_section == "Data and notes":
    st.subheader("🧹 Data Quality and Preprocessing")
    with st.expander("View Data Quality Report"):
        left, right = st.columns(2)

        with left:
            st.write("**Dataset After Preprocessing**")
            st.write(f"Total rows: {len(df):,}")
            st.write(f"Total columns: {len(df.columns)}")
            if preprocessing_summary:
                st.caption(f"Original dataset: {preprocessing_summary.get('original_rows', 'N/A'):,} rows "
                           f"and {preprocessing_summary.get('original_columns', 'N/A')} columns.")

            st.write("**Missing Values After Preprocessing**")
            missing_data = df.isnull().sum().reset_index()
            missing_data.columns = ["Column", "Missing Values"]
            missing_data = missing_data[missing_data["Missing Values"] > 0]
            if missing_data.empty:
                st.success("No missing values remain.")
            else:
                st.dataframe(missing_data, width="stretch")

            st.write("**Preprocessing Decisions**")
            st.markdown("""
            - Completely empty columns were removed in Google Colab.
            - Duplicate rows were removed in Google Colab.
            - Numerical columns were converted to numeric types in Google Colab.
            - Selected text categories were standardised in Google Colab.
            - Missing minimum_nights values were filled using the median.
            - Selected categorical missing values were filled using the mode.
            - reviews_per_month is not fill because some BNB may not have any reviews.
            - Missing prices and review dates were retained rather than guessed.
            """)

        st.write("**Why does data quality matter?**")
        st.write("Data quality is important because missing values, duplicate records and "
                 "inconsistent categories can affect analytical results. Cleaning improves "
                 "reliability and helps prevent misleading conclusions.")

    st.subheader("📋 Airbnb Dataset Preview")
    st.write(f"Showing {len(filtered_df):,} filtered records.")
    st.dataframe(filtered_df, width="stretch", height=350)

    # Allow users to download the filtered dataset as a CSV file.
    st.download_button("⬇️ Download Filtered Dataset",
                       data=filtered_df.to_csv(index=False).encode("utf-8"),
                       file_name="filtered_airbnb.csv", mime="text/csv", key="download_airbnb")

st.markdown("---")
st.caption("London Airbnb Analytics Dashboard | Syed Hasnat Hussain | St20358953")