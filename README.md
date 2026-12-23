# Sales Data Analysis & Interactive Dashboard

## Project Overview

This project focuses on transforming raw sales data into meaningful business insights using Python, Excel, and Power BI.

The project follows an end-to-end data analytics workflow, starting with raw CSV/Excel data, performing data cleaning and preprocessing using Python, organizing the cleaned data into separate Excel sheets, and finally building an interactive Power BI dashboard for sales analysis.

## Tools & Technologies

- **Python** – Data cleaning and preprocessing
- **Pandas** – Data manipulation and transformation
- **Excel** – Storage and organization of cleaned datasets
- **Power BI** – Interactive dashboard development
- **DAX** – Creating measures and calculated columns

## Project Workflow

1. **Data Extraction**
   - Imported raw sales data from an Excel file using Pandas.
   - Examined dataset structure, column information, and missing values.

2. **Data Cleaning Using Python**
   - Checked for missing values.
   - Removed duplicate customer records using Customer ID.
   - Removed duplicate product records using Product ID.
   - Selected relevant columns for customer, product, and sales datasets.
   - Filtered sales records to remove potential outliers where Sales was less than or equal to 10 or greater than or equal to 100,000.

3. **Data Transformation & Export**
   - Separated the cleaned data into three datasets:
     - Customers
     - Products
     - Orders
   - Exported the datasets into a new Excel workbook using Pandas and XlsxWriter.
   - Organized the datasets into separate worksheets.

4. **Power BI Dashboard Development**
   - Imported the cleaned Excel workbook into Power BI.
   - Created relationships between datasets.
   - Created DAX measures and calculated columns.
   - Designed an interactive dashboard for analyzing sales performance.
   - Added interactive filters and slicers for data exploration.

## Data Cleaning with Python

The following Python libraries were used:

```python
import pandas as pd
```

**Key cleaning operations:**

- Checked missing values using `isnull().sum()`.
- Removed duplicate customer records.
- Removed duplicate product records.
- Selected relevant columns for analysis.
- Filtered potential sales outliers.
- Exported cleaned datasets into separate Excel worksheets.

## Dataset Structure

The cleaned Excel workbook contains three worksheets:

| Worksheet | Description |
|---|---|
| Customers | Customer ID, name, segment, location, and region |
| Products | Product ID, category, sub-category, and product name |
| Orders | Order details, dates, customer/product IDs, sales, quantity, discount, and profit |

## Power BI Dashboard

The Power BI dashboard provides an interactive way to explore sales data and analyze business performance.

**Dashboard Preview**

![Sales Dashboard](Dashboard.png)

### Dashboard Features

- Interactive sales data visualization.
- Sales performance analysis.
- Customer and product analysis.
- Category and sub-category analysis.
- Regional sales analysis.
- DAX measures and calculated columns.
- Interactive slicers and filters.

## Project Files

| File | Description |
|---|---|
| `clean.py` | Python script for data cleaning |
| `cleaned_data.xlsx` | Cleaned data containing three worksheets |
| `PowerBI project.pbix` | Interactive Power BI dashboard |
| `Dashboard.png` | Dashboard screenshot |

## Key Learnings

Through this project, I gained practical experience in:

- Data cleaning and preprocessing using Python.
- Working with Pandas for data manipulation.
- Identifying and handling duplicate records.
- Filtering potential outliers.
- Exporting structured datasets to Excel.
- Importing and modeling data in Power BI.
- Creating DAX measures and calculated columns.
- Designing interactive business intelligence dashboards.

## Author

**Roshan Deore**

GitHub: [roshandeore123](https://github.com/roshandeore123)
