"""
Supply Chain Synthetic Data Generator
Generates realistic supply chain data for demand forecasting
"""

import argparse
import numpy as np
import pandas as pd
from datetime import datetime, timedelta
from faker import Faker
import random
from pathlib import Path
from src.utils.config import settings
from src.utils.logger import log

fake = Faker()
Faker.seed(42)
np.random.seed(42)
random.seed(42)


class SupplyChainDataGenerator:
    """Generate synthetic supply chain data"""
    
    def __init__(self, num_products=50, num_warehouses=10, num_suppliers=20, num_days=730):
        self.num_products = num_products
        self.num_warehouses = num_warehouses
        self.num_suppliers = num_suppliers
        self.num_days = num_days
        self.start_date = datetime(2022, 1, 1)
        log.info(f"Initialized data generator: {num_products} products, {num_days} days")
    
    def generate_products(self) -> pd.DataFrame:
        """Generate product master data"""
        log.info("Generating product data...")
        categories = ['Electronics', 'Clothing', 'Food', 'Home & Garden', 'Toys', 
                     'Sports', 'Beauty', 'Automotive', 'Books', 'Health']
        
        products = []
        for i in range(self.num_products):
            product = {
                'product_id': f'PROD_{i:05d}',
                'product_name': fake.catch_phrase(),
                'category': random.choice(categories),
                'sub_category': fake.word(),
                'unit_cost': round(random.uniform(5, 500), 2),
                'unit_price': round(random.uniform(10, 1000), 2),
                'weight_kg': round(random.uniform(0.1, 50), 2),
                'perishable': random.choice([True, False]),
                'lead_time_days': random.randint(1, 60),
                'safety_stock_level': random.randint(10, 500),
                'reorder_point': random.randint(20, 600),
                'supplier_id': f'SUP_{random.randint(0, self.num_suppliers-1):03d}'
            }
            product['profit_margin'] = round(
                (product['unit_price'] - product['unit_cost']) / product['unit_price'] * 100, 2
            )
            products.append(product)
        
        df = pd.DataFrame(products)
        log.info(f"Generated {len(df)} products")
        return df
    
    def generate_warehouses(self) -> pd.DataFrame:
        """Generate warehouse master data"""
        log.info("Generating warehouse data...")
        warehouses = []
        for i in range(self.num_warehouses):
            warehouse = {
                'warehouse_id': f'WH_{i:03d}',
                'warehouse_name': f'{fake.city()} Distribution Center',
                'country': fake.country(),
                'state': fake.state(),
                'city': fake.city(),
                'capacity_units': random.randint(10000, 100000),
                'operating_cost_daily': round(random.uniform(1000, 10000), 2),
                'latitude': float(fake.latitude()),
                'longitude': float(fake.longitude())
            }
            warehouses.append(warehouse)
        
        df = pd.DataFrame(warehouses)
        log.info(f"Generated {len(df)} warehouses")
        return df
    
    def generate_suppliers(self) -> pd.DataFrame:
        """Generate supplier master data"""
        log.info("Generating supplier data...")
        suppliers = []
        for i in range(self.num_suppliers):
            supplier = {
                'supplier_id': f'SUP_{i:03d}',
                'supplier_name': fake.company(),
                'country': fake.country(),
                'reliability_score': round(random.uniform(0.7, 1.0), 2),
                'lead_time_variability': round(random.uniform(0.1, 0.5), 2),
                'min_order_quantity': random.randint(10, 100),
                'payment_terms_days': random.choice([15, 30, 45, 60])
            }
            suppliers.append(supplier)
        
        df = pd.DataFrame(suppliers)
        log.info(f"Generated {len(df)} suppliers")
        return df
    
    def generate_demand(self, products_df: pd.DataFrame) -> pd.DataFrame:
        """Generate historical demand data with seasonality and trends"""
        log.info("Generating demand data...")
        demand_data = []
        
        for _, product in products_df.iterrows():
            base_demand = random.randint(10, 200)
            trend = random.uniform(-0.01, 0.05)
            seasonality_amplitude = random.uniform(0.1, 0.5)
            noise_level = random.uniform(0.05, 0.2)
            
            for day in range(self.num_days):
                current_date = self.start_date + timedelta(days=day)
                
                # Trend component
                trend_component = base_demand * (1 + trend * day / 365)
                
                # Seasonality
                day_of_year = current_date.timetuple().tm_yday
                yearly_seasonality = seasonality_amplitude * np.sin(2 * np.pi * day_of_year / 365)
                weekly_seasonality = 0.1 * np.sin(2 * np.pi * current_date.weekday() / 7)
                
                # Special events
                event_boost = 0
                if current_date.month == 11 and current_date.day >= 20:
                    event_boost = 0.5
                elif current_date.month == 12:
                    event_boost = 0.3
                
                # Random noise
                noise = np.random.normal(0, noise_level)
                
                # Calculate demand
                demand = trend_component * (1 + yearly_seasonality + weekly_seasonality + event_boost + noise)
                demand = max(0, int(demand))
                
                # Stockout probability
                stockout = random.random() < 0.02
                
                demand_record = {
                    'date': current_date,
                    'product_id': product['product_id'],
                    'warehouse_id': f'WH_{random.randint(0, self.num_warehouses-1):03d}',
                    'demand': demand if not stockout else 0,
                    'actual_demand': demand,
                    'stockout': stockout,
                    'day_of_week': current_date.weekday(),
                    'month': current_date.month,
                    'quarter': (current_date.month - 1) // 3 + 1,
                    'year': current_date.year,
                    'is_weekend': current_date.weekday() >= 5,
                    'is_holiday': self._is_holiday(current_date)
                }
                demand_data.append(demand_record)
        
        df = pd.DataFrame(demand_data)
        log.info(f"Generated {len(df)} demand records")
        return df
    
    @staticmethod
    def _is_holiday(date):
        """Simple holiday detection"""
        holidays = [(1, 1), (7, 4), (12, 25)]
        return (date.month, date.day) in holidays
    
    def generate_all_data(self, output_dir: Path = None) -> dict:
        """Generate all datasets"""
        if output_dir is None:
            output_dir = settings.RAW_DATA_DIR
        
        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)
        
        log.info(f"Starting data generation. Output: {output_dir}")
        
        # Generate all data
        products_df = self.generate_products()
        warehouses_df = self.generate_warehouses()
        suppliers_df = self.generate_suppliers()
        demand_df = self.generate_demand(products_df)
        
        # Save to CSV
        products_df.to_csv(output_dir / 'products.csv', index=False)
        warehouses_df.to_csv(output_dir / 'warehouses.csv', index=False)
        suppliers_df.to_csv(output_dir / 'suppliers.csv', index=False)
        demand_df.to_csv(output_dir / 'demand.csv', index=False)
        
        log.info("Data generation complete!")
        log.info(f"Products: {len(products_df)} records")
        log.info(f"Warehouses: {len(warehouses_df)} records")
        log.info(f"Suppliers: {len(suppliers_df)} records")
        log.info(f"Demand: {len(demand_df)} records")
        
        return {
            'products': products_df,
            'warehouses': warehouses_df,
            'suppliers': suppliers_df,
            'demand': demand_df
        }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Generate synthetic supply chain data')
    parser.add_argument('--output', type=str, default=None, help='Output directory')
    parser.add_argument('--num-products', type=int, default=50, help='Number of products')
    parser.add_argument('--num-warehouses', type=int, default=10, help='Number of warehouses')
    parser.add_argument('--num-suppliers', type=int, default=20, help='Number of suppliers')
    parser.add_argument('--num-days', type=int, default=730, help='Number of days')
    
    args = parser.parse_args()
    
    generator = SupplyChainDataGenerator(
        num_products=args.num_products,
        num_warehouses=args.num_warehouses,
        num_suppliers=args.num_suppliers,
        num_days=args.num_days
    )
    
    generator.generate_all_data(output_dir=args.output)