#!/usr/bin/env python
"""Generate synthetic supply chain data"""

import argparse
import logging
from src.data.synthetic_generator import SyntheticDataGenerator
from src.utils.logger import setup_logging

setup_logging(log_level="INFO", log_file="logs/data_generation.log")
logger = logging.getLogger(__name__)


def main():
    parser = argparse.ArgumentParser(description="Generate synthetic supply chain data")
    parser.add_argument("--num-records", type=int, default=1000, help="Number of records to generate")
    parser.add_argument("--num-products", type=int, default=50, help="Number of products")
    parser.add_argument("--output", type=str, default="data/raw/synthetic_data.csv", help="Output file path")
    parser.add_argument("--anomaly-rate", type=float, default=0.05, help="Anomaly rate")
    
    args = parser.parse_args()
    
    logger.info(f"Generating synthetic data: {args.num_records} records, {args.num_products} products")
    
    generator = SyntheticDataGenerator({})
    data = generator.generate_demand_data(args.num_records, args.num_products)
    
    # Add anomalies
    data = generator.add_anomalies(data, args.anomaly_rate)
    
    # Save data
    data.to_csv(args.output, index=False)
    logger.info(f"Data saved to {args.output}")


if __name__ == "__main__":
    main()
