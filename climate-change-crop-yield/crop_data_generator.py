import pandas as pd
import numpy as np
import os

def generate_crop_yield_data(num_records=2500, filename='data/crop_yield_history.csv'):
    np.random.seed(88)
    
    crops = ['Rice', 'Wheat', 'Maize', 'Soybeans']
    regions = ['Punjab', 'Karnataka', 'Maharashtra', 'Uttar Pradesh', 'Andhra Pradesh']
    
    data = []
    
    for i in range(num_records):
        year = np.random.randint(2000, 2025)
        region = np.random.choice(regions)
        crop = np.random.choice(crops)
        
        # Climate features with climate change trends over years
        # Slight warming trend of +0.03 °C per year
        base_temp = {'Punjab': 24.5, 'Karnataka': 22.0, 'Maharashtra': 25.0, 'Uttar Pradesh': 23.5, 'Andhra Pradesh': 26.0}[region]
        temperature = base_temp + (year - 2000) * 0.03 + np.random.normal(0, 1.2)
        
        # Rainfall variation (some dry regions, some wet regions, higher volatility in later years)
        base_rain = {'Punjab': 650.0, 'Karnataka': 1200.0, 'Maharashtra': 950.0, 'Uttar Pradesh': 800.0, 'Andhra Pradesh': 900.0}[region]
        volatility_multiplier = 1.0 + (year - 2000) * 0.015
        rainfall = base_rain + np.random.normal(0, 150.0 * volatility_multiplier)
        rainfall = max(200.0, rainfall) # Crop needs some rain
        
        # Agricultural inputs
        pesticide = np.random.uniform(1.0, 8.0) # Kg/Ha
        fertilizer = np.random.uniform(50.0, 200.0) # Kg/Ha
        soil_quality = np.random.uniform(40.0, 95.0) - (year - 2000) * 0.25 # Slight degradation trend
        
        # Extreme Weather Events (heatwaves, droughts, heavy storms) - frequency increases with years
        extreme_events = np.random.poisson(lam=0.5 + (year - 2000) * 0.04)
        
        # Crop yield math (influences based on agricultural science)
        # Optimal temperature and rainfall windows per crop
        opt_temp = {'Rice': 26.0, 'Wheat': 18.0, 'Maize': 23.0, 'Soybeans': 22.0}[crop]
        opt_rain = {'Rice': 1300.0, 'Wheat': 600.0, 'Maize': 800.0, 'Soybeans': 750.0}[crop]
        
        # Yield calculation
        base_yield = {'Rice': 3.5, 'Wheat': 2.8, 'Maize': 4.0, 'Soybeans': 2.2}[crop]
        
        # Temperature penalty
        temp_penalty = -0.15 * (abs(temperature - opt_temp) ** 1.5)
        # Rainfall penalty
        rain_penalty = -0.08 * (abs(rainfall - opt_rain) / 100.0) ** 1.8
        # Input boosts
        fertilizer_boost = 0.008 * fertilizer
        pesticide_boost = 0.05 * pesticide
        soil_boost = 0.012 * soil_quality
        # Extreme weather penalty
        extreme_weather_penalty = -0.4 * extreme_events
        
        crop_yield = base_yield + temp_penalty + rain_penalty + fertilizer_boost + pesticide_boost + soil_boost + extreme_weather_penalty
        crop_yield = round(max(0.5, crop_yield), 2)
        
        data.append({
            'Year': year,
            'Region': region,
            'Crop_Type': crop,
            'Average_Temperature': round(temperature, 2),
            'Total_Rainfall': round(rainfall, 2),
            'Pesticide_Usage_Kg_Per_Ha': round(pesticide, 2),
            'Fertilizer_Usage_Kg_Per_Ha': round(fertilizer, 2),
            'Extreme_Weather_Events': extreme_events,
            'Soil_Quality_Index': round(soil_quality, 2),
            'Crop_Yield_MT_Per_Ha': crop_yield
        })
        
    df = pd.DataFrame(data)
    
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    df.to_csv(filename, index=False)
    print(f"Generated agricultural dataset with {len(df)} records and saved to {filename}")

if __name__ == '__main__':
    generate_crop_yield_data()
