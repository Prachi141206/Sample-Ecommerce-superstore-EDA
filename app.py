import streamlit as st
import plotly.express as px
import pandas as pd
import warnings
import plotly.figure_factory as ff

warnings.filterwarnings('ignore')

st.set_page_config(page_title="Ecommerce store!!!", page_icon=":bar_chart:", layout="wide")

st.title(" :bar_chart: Sample Ecommerce Store EDA")
st.markdown('<style>div.block-container{padding-top:4rem;}</style>', unsafe_allow_html=True)

fl = st.file_uploader(":file_folder: Upload a file", type=(["csv", "txt", "xlsx", "xls"]))

if fl is not None:
    filename = fl.name
    st.write(filename)

    if filename.endswith((".csv", ".txt")):
        df = pd.read_csv(fl, encoding="ISO-8859-1")
    else:
        df = pd.read_excel(fl)

else:
    # FIX 1: the default file is an Excel file, so it must be read with read_excel
    try:
        df = pd.read_excel("Ecommerce_Dashboard_Dataset.xlsx")
    except FileNotFoundError:
        st.info("Upload a file to begin.")
        st.stop()

# FIX 8: match this dataset's column names to the names used in the dashboard
df = df.rename(columns={
    "Order_Date": "Order Date",
    "Sub_Category": "Sub-Category",
    "Age_Group": "Segment",
})

col1, col2 = st.columns((2))
df["Order Date"] = pd.to_datetime(df["Order Date"])

# Getting the min and max date
startDate = df["Order Date"].min()
endDate = df["Order Date"].max()

with col1:
    date1 = pd.to_datetime(st.date_input("Start Date", startDate))

with col2:
    date2 = pd.to_datetime(st.date_input("End Date", endDate))

# FIX 6: stop if the start date is after the end date
if date1 > date2:
    st.error("Start Date must be on or before End Date.")
    st.stop()

# FIX 2: include the whole end date (previously the last day was dropped)
df = df[(df["Order Date"] >= date1) & (df["Order Date"] < date2 + pd.Timedelta(days=1))].copy()

st.sidebar.header("Choose your filter: ")

# Create for Region
region = st.sidebar.multiselect("Pick your Region", df["Region"].unique())
if not region:
    df2 = df.copy()
else :
    df2 = df[df["Region"].isin(region)]

# Create for State
state = st.sidebar.multiselect("Pick the State", df2["State"].unique())
if not state:
    df3 = df2.copy()
else:
    df3 = df2[df2["State"].isin(state)]

# Create for City
city = st.sidebar.multiselect("Pick the City", df3["City"].unique())
filtered_df = df.copy()

if region:
    filtered_df = filtered_df[filtered_df["Region"].isin(region)]

if state:
    filtered_df = filtered_df[filtered_df["State"].isin(state)]

if city:
    filtered_df = filtered_df[filtered_df["City"].isin(city)]

# Category-wise Sales
category_df = filtered_df.groupby(by=["Category"], as_index=False)["Sales"].sum()

with col1:
    st.subheader("Category wise Sales")
    fig = px.bar(category_df, x="Category", y="Sales", text=['${:,.2f}'.format(x) for x in category_df["Sales"]],)
    fig.update_traces(textposition="outside") 
    # FIX 5: width="stretch" replaces use_container_width; invalid height=200 removed
    st.plotly_chart(fig, width="stretch")

with col2:
    st.subheader("Region wise Sales")
    fig = px.pie(df, values="Sales", names="Region", hole=0.5)
    fig.update_traces(textposition="outside", textinfo="label+percent")
    st.plotly_chart(fig, width="stretch")

cl1, cl2 = st.columns((2))

with cl1:
    with st.expander("Category_ViewData"):
        st.write(category_df.style.background_gradient(cmap="Blues"))
        csv = category_df.to_csv(index=False).encode('utf-8')
        st.download_button("Download Data", data=csv, file_name="Category.csv", mime="text/csv",
                           help='Click here to download the data as a CSV file')

with cl2:
    with st.expander("Region_ViewData"):
        region_df = df.groupby(by="Region", as_index=False)["Sales"].sum()
        st.write(region_df.style.background_gradient(cmap="Oranges"))
        csv = region_df.to_csv(index=False).encode('utf-8')
        st.download_button("Download Data", data=csv, file_name="Region.csv", mime="text/csv",
                           help='Click here to download the data as a CSV file')

# Time Series Analysis
filtered_df["month_year"] = filtered_df["Order Date"].dt.to_period("M")
st.subheader('Time Series Analysis')

linechart = filtered_df.groupby("month_year", as_index=False)["Sales"].sum()
linechart["month_year"] = linechart["month_year"].dt.strftime("%Y : %b")

fig2 = px.line(linechart, x="month_year", y="Sales", labels={"Sales": "Amount"},
               height=500, width=1000)
st.plotly_chart(fig2, width="stretch")

with st.expander("View Data of TimeSeries:"):
    st.write(linechart.T.style.background_gradient(cmap="Blues"))
    csv = linechart.to_csv(index=False).encode("utf-8")
    st.download_button('Download Data', data=csv, file_name="TimeSeries.csv", mime='text/csv')

# Create a treemap based on Region, Category, Sub-Category
st.subheader("Hierarchical view of Sales using TreeMap")
fig3 = px.treemap(filtered_df, path=["Region", "Category", "Sub-Category"], values="Sales",
                  hover_data=["Sales"], color="Sub-Category")
fig3.update_layout(width=800, height=650)
st.plotly_chart(fig3, width="stretch")

chart1, chart2 = st.columns((2))

with chart1:
    st.subheader('Age Group wise Sales')
    fig = px.pie(filtered_df, values="Sales", names="Segment")
    fig.update_traces(textposition="inside", textinfo="label+percent")
    st.plotly_chart(fig, width="stretch")

with chart2:
    st.subheader('Category wise Sales')
    fig = px.pie(filtered_df, values="Sales", names="Category")
    fig.update_traces(textposition="inside", textinfo="label+percent")
    st.plotly_chart(fig, width="stretch")

# Month-wise Sub-Category Sales Summary
st.subheader(":point_right: Month wise Sub-Category Sales Summary")

with st.expander("Summary_Table"):
    # FIX 4: use filtered_df so the sidebar filters apply to this table
    df_sample = filtered_df[0:5][["Region", "State", "City", "Category", "Sales", "Profit", "Quantity"]]
    fig = ff.create_table(df_sample, colorscale="Cividis")
    st.plotly_chart(fig, width="stretch")

    st.markdown("Month wise sub-Category Table")

    # FIX 3: pivot on month_year (a Period) so months are in date order and
    # the same month of different years is not added together
    sub_category_Year = pd.pivot_table(
        data=filtered_df,
        values="Sales",
        index=["Sub-Category"],
        columns="month_year",
        aggfunc="sum",
        fill_value=0
    )
    sub_category_Year.columns = sub_category_Year.columns.strftime("%b %Y")

    st.write(sub_category_Year.style.background_gradient(cmap="Blues"))

# Create a scatter plot
data1 = px.scatter(filtered_df, x="Sales", y="Profit", size="Quantity")

data1.update_layout(
    title="Relationship between Sales and Profits using Scatter Plot.",
    title_font=dict(size=20),
    xaxis=dict(title="Sales", title_font=dict(size=19)),
    yaxis=dict(title="Profit", title_font=dict(size=19))
)

st.plotly_chart(data1, width="stretch")

with st.expander("View Data"):
    # FIX 7: show the first 500 rows with all columns, not an arbitrary column slice
    st.write(filtered_df.head(500).style.background_gradient(cmap="Oranges"))

# Download Filtered DataSet
csv = filtered_df.to_csv(index=False).encode('utf-8')

st.download_button(
    'Download Filtered Data',
    data=csv,
    file_name="Filtered_Data.csv",
    mime="text/csv"
)