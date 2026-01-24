"""
Convenience script to generate synthetic data.
"""

from src.data.synthetic_generator import SupplyChainDataGenerator
from src.utils.logger import log

if __name__ == "__main__":
    log.info("Starting data generation...")
    
    generator = SupplyChainDataGenerator(
        num_products=100,
        num_warehouses=10,
        num_suppliers=20,
        num_days=730  # 2 years
    )
    
    generator.generate_all_data()
    
    log.info("Data generation complete! Check data/raw/ folder")