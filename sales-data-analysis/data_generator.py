import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os

def generate_sales_data(num_orders=5000, filename='sales_data.csv'):
    np.random.seed(42)
    
    # Define lookup lists
    categories = ['Electronics', 'Furniture', 'Office Supplies']
    subcategories = {
        'Electronics': ['Phones', 'Accessories', 'Copiers', 'Machines'],
        'Furniture': ['Chairs', 'Tables', 'Bookcases', 'Furnishings'],
        'Office Supplies': ['Paper', 'Binders', 'Art', 'Fasteners', 'Envelopes']
    }
    products = {
        'Phones': ['iPhone 13', 'Samsung Galaxy S21', 'Google Pixel 6', 'OnePlus 9'],
        'Accessories': ['Logitech Mouse', 'Apple Keyboard', 'USB-C Cable', 'Noise-Cancelling Headphones'],
        'Copiers': ['HP LaserJet Copier', 'Canon ImageClass', 'Brother Monochrome Printer'],
        'Machines': ['3D Printer Pro', 'Heavy Duty Shredder', 'POS Terminal'],
        'Chairs': ['Ergonomic Office Chair', 'Leather Executive Chair', 'Stackable Conference Chair'],
        'Tables': ['Standing Desk', 'Conference Table', 'Wooden Coffee Table'],
        'Bookcases': ['5-Shelf Wood Bookcase', 'Metal Storage Shelf', 'Floating Wall Shelves'],
        'Furnishings': ['Desk Lamp', 'Anti-Fatigue Floor Mat', 'Waste Basket', 'Wall Clock'],
        'Paper': ['Letter Size Copy Paper', 'Premium Cardstock', 'Sticky Notes Pack'],
        'Binders': ['3-Ring Binder 2-inch', 'Clear View Presentation Folder', 'Heavy Duty Binder Pocket'],
        'Art': ['Sketchbook', 'Dual-Tip Brush Markers', 'Colored Pencils Set'],
        'Fasteners': ['Paper Clips Assorted', 'Rubber Bands Pack', 'Push Pins Plastic'],
        'Envelopes': ['Self-Seal Mailing Envelopes', 'Bubble Mailers', 'Catalog Envelopes']
    }
    
    regions = ['East', 'West', 'Central', 'South']
    states = {
        'East': ['New York', 'Pennsylvania', 'Massachusetts', 'New Jersey'],
        'West': ['California', 'Washington', 'Oregon', 'Arizona'],
        'Central': ['Texas', 'Illinois', 'Michigan', 'Ohio'],
        'South': ['Florida', 'North Carolina', 'Georgia', 'Virginia']
    }
    cities = {
        'New York': 'New York City', 'Pennsylvania': 'Philadelphia', 'Massachusetts': 'Boston', 'New Jersey': 'Newark',
        'California': 'Los Angeles', 'Washington': 'Seattle', 'Oregon': 'Portland', 'Arizona': 'Phoenix',
        'Texas': 'Houston', 'Illinois': 'Chicago', 'Michigan': 'Detroit', 'Ohio': 'Columbus',
        'Florida': 'Miami', 'North Carolina': 'Charlotte', 'Georgia': 'Atlanta', 'Virginia': 'Richmond'
    }
    
    customer_names = [
        'Hanumant Rangannavar', 'Aarav Sharma', 'Aditya Verma', 'Ananya Patel', 'Diya Iyer',
        'John Doe', 'Jane Smith', 'Michael Brown', 'Emily Davis', 'David Wilson',
        'Sarah Martinez', 'James Anderson', 'Elizabeth Thomas', 'Robert Taylor', 'Linda White'
    ]
    
    # Start generating data
    orders = []
    start_date = datetime(2023, 1, 1)
    
    for i in range(1, num_orders + 1):
        order_id = f"CA-2023-{100000 + i}" if i % 2 == 0 else f"US-2024-{100000 + i}"
        order_days_offset = np.random.randint(0, 1095) # 3 years range
        order_date = start_date + timedelta(days=order_days_offset)
        ship_date = order_date + timedelta(days=np.random.randint(2, 7))
        
        ship_mode = np.random.choice(['Standard Class', 'Second Class', 'First Class', 'Same Day'], p=[0.6, 0.2, 0.15, 0.05])
        customer_id = f"CUST-{np.random.randint(1001, 1025)}"
        customer_name = np.random.choice(customer_names)
        
        region = np.random.choice(regions)
        state = np.random.choice(states[region])
        city = cities[state]
        
        category = np.random.choice(categories)
        subcategory = np.random.choice(subcategories[category])
        product_name = np.random.choice(products[subcategory])
        product_id = f"PROD-{category[:3].upper()}-{np.random.randint(10000, 99999)}"
        
        quantity = int(np.random.choice([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], p=[0.2, 0.25, 0.15, 0.12, 0.1, 0.08, 0.04, 0.03, 0.02, 0.01]))
        
        # Base price per unit
        base_price = {
            'Electronics': np.random.uniform(50.0, 1200.0),
            'Furniture': np.random.uniform(30.0, 800.0),
            'Office Supplies': np.random.uniform(2.0, 100.0)
        }[category]
        
        discount = np.random.choice([0.0, 0.1, 0.15, 0.2, 0.3, 0.5], p=[0.6, 0.1, 0.05, 0.15, 0.07, 0.03])
        sales = round(base_price * quantity * (1.0 - discount), 2)
        
        # Calculate profit margin (influenced by category and discount)
        margin_pct = {
            'Electronics': np.random.uniform(0.1, 0.35) - (discount * 0.8),
            'Furniture': np.random.uniform(0.05, 0.2) - (discount * 0.9),
            'Office Supplies': np.random.uniform(0.15, 0.5) - (discount * 0.6)
        }[category]
        
        profit = round(sales * margin_pct, 2)
        
        # Add random outliers (e.g. very large return/loss or huge profit)
        if np.random.random() < 0.02:
            profit = round(-sales * np.random.uniform(0.2, 0.6), 2) # Loss
            
        orders.append({
            'Order_ID': order_id,
            'Order_Date': order_date.strftime('%Y-%m-%d'),
            'Ship_Date': ship_date.strftime('%Y-%m-%d'),
            'Ship_Mode': ship_mode,
            'Customer_ID': customer_id,
            'Customer_Name': customer_name,
            'Region': region,
            'State': state,
            'City': city,
            'Product_ID': product_id,
            'Category': category,
            'Subcategory': subcategory,
            'Product_Name': product_name,
            'Sales': sales,
            'Quantity': quantity,
            'Discount': discount,
            'Profit': profit
        })
        
    df = pd.DataFrame(orders)
    
    # Introduce some synthetic missing values and duplicates to clean in the notebook
    # 1. 20 missing values in Customer_Name
    df.loc[df.sample(20).index, 'Customer_Name'] = np.nan
    # 2. 15 missing values in State
    df.loc[df.sample(15).index, 'State'] = np.nan
    # 3. 10 duplicate rows
    duplicates = df.sample(10)
    df = pd.concat([df, duplicates], ignore_index=True)
    
    # Ensure directory exists and save
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    df.to_csv(filename, index=False)
    print(f"Generated {len(df)} transactions and saved to {filename}")

if __name__ == '__main__':
    generate_sales_data(filename='data/raw_sales_data.csv')
