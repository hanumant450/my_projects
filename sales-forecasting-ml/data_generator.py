import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os

def generate_time_series_sales(start_date_str='2021-01-01', end_date_str='2024-12-31', filename='data/historical_sales.csv'):
    np.random.seed(123)
    
    start_date = datetime.strptime(start_date_str, '%Y-%m-%d')
    end_date = datetime.strptime(end_date_str, '%Y-%m-%d')
    date_range = [start_date + timedelta(days=x) for x in range((end_date - start_date).days + 1)]
    
    data = []
    base_sales = 5000.0
    trend_coefficient = 1.5 # Steady upward growth per day
    
    for i, date in enumerate(date_range):
        # Trend component
        trend = base_sales + (i * trend_coefficient)
        
        # Yearly Seasonality component (sine wave peak in late November/December, drop in January)
        day_of_year = date.timetuple().tm_yday
        seasonality = 1500 * np.sin(2 * np.pi * (day_of_year - 80) / 365.25)
        
        # Boost sales in late Q4 (holiday shopping)
        holiday_boost = 0.0
        if date.month == 11 and date.day >= 20: # Thanksgiving / Black Friday
            holiday_boost = np.random.uniform(2000.0, 4500.0)
        elif date.month == 12: # Christmas rush
            holiday_boost = np.random.uniform(1500.0, 4000.0)
            
        # Weekly pattern (higher sales on Wednesday/Thursday/Friday than Sunday)
        weekday = date.weekday()
        weekly_factor = {0: -200, 1: 0, 2: 300, 3: 400, 4: 500, 5: -100, 6: -300}[weekday]
        
        # Noise
        noise = np.random.normal(0, 400)
        
        daily_sales = max(100.0, trend + seasonality + holiday_boost + weekly_factor + noise)
        
        # Derived values: Transaction count and average order value
        transactions = int(max(10, np.random.poisson(daily_sales / 150.0)))
        aov = round(daily_sales / transactions, 2)
        
        data.append({
            'Date': date.strftime('%Y-%m-%d'),
            'Sales': round(daily_sales, 2),
            'Transactions': transactions,
            'Average_Order_Value': aov
        })
        
    df = pd.DataFrame(data)
    
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    df.to_csv(filename, index=False)
    print(f"Generated {len(df)} daily records and saved to {filename}")

if __name__ == '__main__':
    generate_time_series_sales()
