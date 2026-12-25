# 📊 Superstore Exploratory Data Analysis (EDA) Dashboard

## 📌 Project Overview

This project is an interactive **Exploratory Data Analysis (EDA) Dashboard** built using Python and Streamlit. It allows users to upload a Superstore dataset, apply dynamic filters, and explore sales performance through interactive visualizations and data summaries.

The dashboard helps analyze sales across different regions, categories, customer segments, cities, and time periods. Users can also download the filtered dataset for further analysis.

## 🎯 Project Objectives

- Analyze overall sales performance.
- Compare sales across different product categories and regions.
- Understand monthly sales trends.
- Explore sales distribution across customer segments.
- Identify relationships between sales and profit.
- Allow users to filter and download relevant data.

## ✨ Key Features

### 1. Dataset Upload
- Upload datasets in CSV, TXT, XLSX, and XLS formats.
- Automatically load the default Superstore dataset when no file is uploaded.

### 2. Interactive Filters
- Filter data using a selected date range.
- Select multiple regions, states, and cities.
- Apply filters together to dynamically update the dashboard.

### 3. Sales Analysis
- Category-wise Sales – Bar Chart
- Region-wise Sales – Donut Chart
- Segment-wise Sales – Pie Chart
- Category-wise Sales Distribution – Pie Chart

### 4. Time Series Analysis
- Visualize monthly sales trends using a line chart.
- Identify changes in sales performance over time.

### 5. Hierarchical Sales Analysis
- Explore sales using an interactive Treemap.
- Analyze sales across Region, Category, and Sub-Category.

### 6. Sub-Category Analysis
- View a sample of the dataset.
- Analyze monthly sales across different sub-categories using a Pivot Table.

### 7. Sales vs Profit Analysis
- Explore the relationship between Sales and Profit using a Scatter Plot.
- Bubble size represents Quantity.

### 8. Data Export
- Download category-wise sales summaries.
- Download region-wise sales summaries.
- Download monthly time series data.
- Download the complete dataset after applying the selected filters.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data cleaning, manipulation, and aggregation |
| Streamlit | Interactive web dashboard |
| Plotly Express | Interactive data visualizations |
| Plotly Figure Factory | Data table visualization |

## 📂 Project Structure

```text
Superstore-EDA/
│
├── app.py
├── Superstore.csv
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to the Project Folder

```bash
cd Superstore-EDA
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

Alternatively, install the libraries directly:

```bash
pip install streamlit pandas plotly openpyxl
```

### Step 4: Run the Application

```bash
streamlit run app.py
```

The dashboard will open in your default web browser.

## 📊 Dashboard Analysis

The dashboard provides multiple perspectives of the Superstore dataset:

- **Sales Performance:** Understand how sales are distributed across categories and regions.
- **Geographical Analysis:** Explore regional, state-wise, and city-wise sales.
- **Time-Based Analysis:** Identify monthly sales patterns and trends.
- **Customer Segment Analysis:** Compare sales across different customer segments.
- **Product Analysis:** Explore category and sub-category performance.
- **Profitability Analysis:** Examine the relationship between sales and profit.

## 💡 Key Learnings

Through this project, I gained practical experience in:

- Data manipulation and aggregation using Pandas.
- Building interactive dashboards using Streamlit.
- Creating visualizations using Plotly.
- Implementing dynamic filters for data exploration.
- Performing time-series and hierarchical analysis.
- Using Pivot Tables for summarizing business data.
- Exporting filtered datasets into CSV format.
- Understanding how data visualization supports business decision-making.

## 🚀 Future Improvements

- Add KPI cards for Total Sales, Total Profit, and Total Orders.
- Include profit margin and discount analysis.
- Add customer-level analysis.
- Deploy the dashboard online.
- Generate automated business insights from the dataset.

## 👩‍💻 Author

**Prachi**

B.Sc. Computer Science Student | Aspiring Data Analyst

Interested in Data Analytics, Business Analytics, Python, and Data Visualization.

---

⭐ If you find this project useful, feel free to explore the repository!
