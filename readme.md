RetailMart Daily Sales ETL Pipeline

A Python-based ETL (Extract, Transform, Load) pipeline that processes RetailMart's daily sales data from multiple CSV files, cleans and transforms the data, and stores it in a SQLite database for reporting and analysis.

📌 Project Overview

RetailMart receives daily sales information from different stores in CSV format. Since the data may contain missing values, duplicate records, and inconsistent formats, this project automates the complete data processing workflow.

The pipeline extracts raw data, performs data cleaning and transformation, calculates important business metrics, and loads the processed data into a SQLite database for easy querying and reporting.

Workflow
Extract
Read sales, product, and store data from CSV files.
Load the files into Pandas DataFrames.
Transform
Remove duplicate records.
Handle missing values.
Convert columns to appropriate data types.
Merge datasets using common keys.
Calculate:
Total Sale Amount
Profit
Profit Margin (%)
Load
Store the cleaned and transformed data into a SQLite database.
Create separate tables for sales, products, stores, and the final analytical dataset.
🛠️ Tech Stack
Programming Language: Python 3.8+
Libraries: Pandas, NumPy
Database: SQLite3
📦 Prerequisites

Install the required Python packages before running the project.

pip install pandas numpy
▶️ How to Run

Generate the sample datasets:

python generate_data.py

Run the ETL pipeline:

python pipeline.py
📂 Output

After execution, the pipeline will:

Read all input CSV files.
Clean and transform the data.
Compute sales and profit-related metrics.
Create a SQLite database containing structured tables ready for reporting and analysis.