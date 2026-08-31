import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

def simulate_logistics_data(n_samples=500):
    np.random.seed(42)
    # Generate distances (km) and weights (kg)
    distances = np.random.uniform(50, 1200, n_samples)
    weights = np.random.uniform(5, 500, n_samples)
    
    # Cost is a function of distance/weight + noise
    costs = 50 + (distances * 1.2) + (weights * 0.8) + np.random.normal(0, 100, n_samples)
    
    # Delivery time is a function of distance + noise (delays)
    delivery_times = (distances / 150) + np.random.normal(1, 0.8, n_samples)
    delivery_times = np.maximum(delivery_times, 0.5) # Prevent negative times
    
    routes = np.random.choice(['Route A (North)', 'Route B (South)', 'Route C (East)', 'Route D (West)'], n_samples)
    
    return pd.DataFrame({
        'Distance_km': distances,
        'Weight_kg': weights,
        'Transport_Cost_USD': costs,
        'Delivery_Time_Days': delivery_times,
        'Route': routes
    })

def generate_visualizations(df):
    # 1. Delivery Times Distribution
    plt.figure(figsize=(8, 5))
    sns.histplot(df['Delivery_Time_Days'], bins=25, kde=True, color='skyblue')
    plt.title('Distribution of Delivery Times (Days)')
    plt.xlabel('Delivery Time (Days)')
    plt.ylabel('Frequency')
    plt.tight_layout()
    plt.show()
    
    # 2. Cost vs Distance by Route
    plt.figure(figsize=(8, 5))
    sns.scatterplot(data=df, x='Distance_km', y='Transport_Cost_USD', hue='Route', alpha=0.7)
    plt.title('Transportation Cost vs. Distance by Route')
    plt.xlabel('Distance (km)')
    plt.ylabel('Transport Cost (USD)')
    plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.tight_layout()
    plt.show()
    
    # 3. Correlation Heatmap
    plt.figure(figsize=(7, 5))
    corr = df[['Distance_km', 'Weight_kg', 'Transport_Cost_USD', 'Delivery_Time_Days']].corr()
    sns.heatmap(corr, annot=True, cmap='coolwarm', fmt=".2f", cbar=True)
    plt.title('Correlation Heatmap of Logistics Variables')
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    df = simulate_logistics_data()
    print(f"Data Simulation Complete. Dataset Shape: {df.shape}")
    generate_visualizations(df)
