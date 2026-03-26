# 📊 Sales Data Analysis Report – Week 4 Project

## 👤 Author
Pradip Rathod  

## 📅 Project Week
Week 4 – Data Visualization & Complete Data Analysis Project

---

## 🎯 Project Objective

The goal of this project is to perform a complete data analysis workflow using Python.  
This includes:
- Loading real-world sales data
- Cleaning and analyzing the dataset
- Visualizing key insights using charts
- Presenting meaningful business insights

---

## 📁 Dataset Overview

- **File Name:** sales_data.csv  
- **Number of Rows:** 100  
- **Number of Columns:** 7  

### Columns Description:
| Column Name   | Description |
|--------------|-------------|
| Date         | Sales transaction date |
| Product      | Product name |
| Quantity     | Number of items sold |
| Price        | Price per unit |
| Customer_ID  | Unique customer identifier |
| Region       | Sales region |
| Total_Sales  | Total sales value |

---

## 🧹 Data Cleaning Process

The following cleaning steps were applied:
- Checked for missing values
- Filled missing `Quantity` values with 0
- Calculated missing `Total_Sales` using `Quantity × Price`
- Ensured correct data types for numerical analysis

---

## 📈 Data Analysis Performed

### Key Metrics Calculated:
- **Total Revenue**
- **Average Sales Value**
- **Highest Sale**
- **Lowest Sale**
- **Best-Selling Product**

### Summary Results:
- Total Revenue is significantly driven by high-value products
- Laptop is identified as the best-selling product
- Sales vary across different products and regions

---

## 📊 Visualizations Created

The following charts were generated using **Matplotlib**:

### 1️⃣ Bar Chart – Sales by Product
- Compares total sales across product categories
- Helps identify top-performing products

### 2️⃣ Line Chart – Sales Trend
- Shows sales trend over time
- Useful for identifying growth or decline patterns

### 3️⃣ Pie Chart – Sales Distribution
- Shows percentage contribution of each product to total sales

All charts are saved inside the `visualizations/` folder.

---

## 💡 Key Insights

- High-priced products contribute most to total revenue
- Certain products dominate overall sales
- Visualization makes trends and comparisons easy to understand
- Data analysis supports better business decision-making

---

## 🛠️ Tools & Technologies Used

- **Python**
- **Pandas** (data manipulation)
- **Matplotlib** (data visualization)
- **GitHub** (project version control)

---

## ✅ Conclusion

This project demonstrates a complete data analysis pipeline:
- Data loading
- Cleaning
- Analysis
- Visualization
- Insight generation

It successfully meets all Week 4 requirements and provides a strong foundation for real-world data analysis projects.

---

## 📌 Future Improvements

- Add region-wise analysis
- Use interactive visualizations
- Automate report generation
- Analyze monthly or yearly trends

---

🎉 **Project Completed Successfully!**
