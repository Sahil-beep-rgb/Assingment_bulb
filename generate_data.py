import pandas as pd
import numpy as np

# -----------------------------
# Creating Products Dataset
# -----------------------------
products_data = {
    'product_id': [101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120],
    'product_name': [
        'Dove Beauty Soap',
        'Parle-G Biscuits',
        'Nescafe Classic Coffee',
        'Saffola Gold Oil',
        'Mother Dairy Milk 1L',
        'Everest Garam Masala',
        'Patanjali Wheat Flour 5kg',
        'Vim Dishwash Liquid',
        'Colgate Strong Teeth Toothpaste',
        "Kellogg's Corn Flakes",
        'Tropicana Mixed Fruit Juice',
        'Tata Sampann Toor Dal',
        'Lays Magic Masala Chips',
        "Haldiram's Bhujia",
        'Good Day Butter Cookies',
        'Clinic Plus Shampoo',
        'Harpic Toilet Cleaner',
        'Amul Cheese Slices',
        'Red Label Tea 500g',
        'Fortune Basmati Rice 5kg'
    ],
    'category': [
        'Personal Care',
        'Bakery',
        'Beverages',
        'Cooking Oil',
        'Dairy',
        'Spices',
        'Grocery',
        'Household',
        'Personal Care',
        'Breakfast',
        'Beverages',
        'Grocery',
        'Snacks',
        'Snacks',
        'Bakery',
        'Personal Care',
        'Household',
        'Dairy',
        'Beverages',
        'Grocery'
    ],
    'price': [
        58.0,20.0,165.0,210.0,68.0,92.0,245.0,115.0,110.0,190.0,
        135.0,165.0,30.0,95.0,45.0,180.0,125.0,145.0,295.0,520.0
    ]
}

pd.DataFrame(products_data).to_csv("products.csv", index=False)

# -----------------------------
# Creating Stores Dataset
# -----------------------------
stores_data = {
    'store_id': [1,2,3,4,5,6,7,8,9,10],
    'store_name': [
        'RetailMart Baner',
        'RetailMart Banjara Hills',
        'RetailMart Sector 17',
        'RetailMart T Nagar',
        'RetailMart Hazratganj',
        'RetailMart Vesu',
        'RetailMart Civil Lines',
        'RetailMart Patia',
        'RetailMart Lalpur',
        'RetailMart Panjim'
    ],
    'city': [
        'Pune',
        'Hyderabad',
        'Chandigarh',
        'Chennai',
        'Lucknow',
        'Surat',
        'Prayagraj',
        'Bhubaneswar',
        'Ranchi',
        'Goa'
    ],
    'region': [
        'West',
        'South',
        'North',
        'South',
        'North',
        'West',
        'North',
        'East',
        'East',
        'West'
    ]
}

pd.DataFrame(stores_data).to_csv("stores.csv", index=False)

# -----------------------------
# Creating Sales Dataset
# -----------------------------
sales_data = {
    'sale_id': [
        3001,3002,3003,3004,3005,3006,3007,3008,3009,3010,
        3011,3012,3013,3014,3015,3016,3017,3018,3019,3020,
        3020,3014
    ],
    'store_id': [
        1,2,3,4,5,2,1,3,4,5,
        1,2,3,4,5,1,2,3,4,5,
        5,4
    ],
    'product_id': [
        101,103,105,107,110,112,113,114,108,109,
        116,117,118,119,120,111,102,104,106,115,
        115,119
    ],
    'quantity': [
        3,2,np.nan,1,2,4,5,np.nan,3,2,
        1,2,3,1,2,4,6,2,3,5,
        5,1
    ],
    'sale_date': [
        '2026-06-20','2026-06-20','2026-06-20','2026-06-21','2026-06-21',
        '2026-06-21','2026-06-22','2026-06-22','2026-06-22','2026-06-23',
        '2026-06-23','2026-06-23','2026-06-24','2026-06-24','2026-06-24',
        '2026-06-25','2026-06-25','2026-06-25','2026-06-26','2026-06-26',
        '2026-06-26','2026-06-24'
    ],
    'amount': [
        174.0,330.0,68.0,245.0,np.nan,660.0,150.0,95.0,345.0,220.0,
        180.0,250.0,np.nan,295.0,1040.0,540.0,120.0,420.0,276.0,225.0,
        225.0,295.0
    ]
}

pd.DataFrame(sales_data).to_csv("sales_data.csv", index=False)

print("Mock datasets generated successfully with intentional anomalies.")