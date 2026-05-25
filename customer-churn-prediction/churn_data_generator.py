import pandas as pd
import numpy as np
import os

def generate_churn_dataset(num_customers=3000, filename='data/telecom_churn.csv'):
    np.random.seed(45)
    
    customer_ids = [f"CUST-{200000 + i}" for i in range(1, num_customers + 1)]
    
    genders = np.random.choice(['Male', 'Female'], size=num_customers)
    senior_citizens = np.random.choice([0, 1], p=[0.85, 0.15], size=num_customers)
    partners = np.random.choice(['Yes', 'No'], p=[0.48, 0.52], size=num_customers)
    dependents = np.random.choice(['Yes', 'No'], p=[0.3, 0.7], size=num_customers)
    
    # Contract type distribution
    contracts = np.random.choice(['Month-to-month', 'One year', 'Two year'], p=[0.55, 0.22, 0.23], size=num_customers)
    
    # Tenure ranges depending on contract
    tenures = []
    for contract in contracts:
        if contract == 'Month-to-month':
            tenures.append(int(np.clip(np.random.exponential(scale=10) + 1, 1, 72)))
        elif contract == 'One year':
            tenures.append(int(np.clip(np.random.normal(loc=36, scale=12), 12, 72)))
        else: # Two year
            tenures.append(int(np.clip(np.random.normal(loc=58, scale=8), 24, 72)))
            
    phone_service = np.random.choice(['Yes', 'No'], p=[0.90, 0.10], size=num_customers)
    
    multiple_lines = []
    for phone in phone_service:
        if phone == 'Yes':
            multiple_lines.append(np.random.choice(['Yes', 'No'], p=[0.45, 0.55]))
        else:
            multiple_lines.append('No phone service')
            
    internet_service = np.random.choice(['DSL', 'Fiber optic', 'No'], p=[0.35, 0.45, 0.20], size=num_customers)
    
    # Add-on services (dependent on internet service)
    online_security = []
    online_backup = []
    device_protection = []
    tech_support = []
    streaming_tv = []
    streaming_movies = []
    
    for internet in internet_service:
        if internet != 'No':
            online_security.append(np.random.choice(['Yes', 'No'], p=[0.3, 0.7]))
            online_backup.append(np.random.choice(['Yes', 'No'], p=[0.35, 0.65]))
            device_protection.append(np.random.choice(['Yes', 'No'], p=[0.35, 0.65]))
            tech_support.append(np.random.choice(['Yes', 'No'], p=[0.3, 0.7]))
            streaming_tv.append(np.random.choice(['Yes', 'No'], p=[0.4, 0.6]))
            streaming_movies.append(np.random.choice(['Yes', 'No'], p=[0.4, 0.6]))
        else:
            online_security.append('No internet service')
            online_backup.append('No internet service')
            device_protection.append('No internet service')
            tech_support.append('No internet service')
            streaming_tv.append('No internet service')
            streaming_movies.append('No internet service')
            
    paperless_billing = np.random.choice(['Yes', 'No'], p=[0.6, 0.4], size=num_customers)
    payment_methods = np.random.choice(
        ['Electronic check', 'Mailed check', 'Bank transfer (automatic)', 'Credit card (automatic)'],
        p=[0.34, 0.23, 0.21, 0.22],
        size=num_customers
    )
    
    # Calculate Monthly Charges
    monthly_charges = []
    for i in range(num_customers):
        charge = 20.0 # Base rate
        if phone_service[i] == 'Yes':
            charge += 10.0
            if multiple_lines[i] == 'Yes':
                charge += 15.0
        if internet_service[i] == 'DSL':
            charge += 30.0
        elif internet_service[i] == 'Fiber optic':
            charge += 55.0
            
        # Add-ons cost
        if online_security[i] == 'Yes': charge += 8.0
        if online_backup[i] == 'Yes': charge += 7.0
        if device_protection[i] == 'Yes': charge += 7.0
        if tech_support[i] == 'Yes': charge += 8.0
        if streaming_tv[i] == 'Yes': charge += 12.0
        if streaming_movies[i] == 'Yes': charge += 12.0
        
        # Add slight noise to charges
        charge += np.random.uniform(-5.0, 5.0)
        monthly_charges.append(round(max(15.0, charge), 2))
        
    total_charges = [round(monthly_charges[i] * tenures[i], 2) for i in range(num_customers)]
    
    # Churn probability logic (creating a realistic distribution)
    # Higher churn if Month-to-month contract, low tenure, high charges, Fiber optic, no security/support
    churn_labels = []
    for i in range(num_customers):
        prob = 0.05 # Baseline churn probability
        
        if contracts[i] == 'Month-to-month':
            prob += 0.35
        elif contracts[i] == 'One year':
            prob += 0.08
            
        if tenures[i] < 6:
            prob += 0.25
        elif tenures[i] < 18:
            prob += 0.12
        elif tenures[i] > 48:
            prob -= 0.15
            
        if internet_service[i] == 'Fiber optic':
            prob += 0.15
            
        if online_security[i] == 'No':
            prob += 0.08
        if tech_support[i] == 'No':
            prob += 0.08
            
        if payment_methods[i] == 'Electronic check':
            prob += 0.10
            
        if senior_citizens[i] == 1:
            prob += 0.05
            
        prob = np.clip(prob, 0.01, 0.95)
        churn = np.random.choice(['Yes', 'No'], p=[prob, 1.0 - prob])
        churn_labels.append(churn)
        
    df = pd.DataFrame({
        'Customer_ID': customer_ids,
        'Gender': genders,
        'Senior_Citizen': senior_citizens,
        'Partner': partners,
        'Dependents': dependents,
        'Tenure': tenures,
        'Phone_Service': phone_service,
        'Multiple_Lines': multiple_lines,
        'Internet_Service': internet_service,
        'Online_Security': online_security,
        'Online_Backup': online_backup,
        'Device_Protection': device_protection,
        'Tech_Support': tech_support,
        'Streaming_TV': streaming_tv,
        'Streaming_Movies': streaming_movies,
        'Contract': contracts,
        'Paperless_Billing': paperless_billing,
        'Payment_Method': payment_methods,
        'Monthly_Charges': monthly_charges,
        'Total_Charges': total_charges,
        'Churn': churn_labels
    })
    
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    df.to_csv(filename, index=False)
    print(f"Generated churn dataset with {len(df)} records and saved to {filename}")

if __name__ == '__main__':
    generate_churn_dataset()
