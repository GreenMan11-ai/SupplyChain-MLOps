# Demand Forecasting Model

## Overview
This model predicts future demand for products in the supply chain.

## Model Variants
- LSTM (Long Short-Term Memory)
- Prophet (Facebook's time series library)
- XGBoost (Gradient Boosting)
- Ensemble (weighted combination)

## Features
- **Lag Features**: Previous 1, 7, 30 day demand
- **Rolling Averages**: 7, 14, 30 day moving averages
- **Temporal Features**: Day of week, month, quarter, weekend indicator
- **Seasonal Components**: Yearly, monthly, weekly seasonality

## Performance Metrics
- **RMSE**: Root Mean Squared Error
- **MAE**: Mean Absolute Error
- **MAPE**: Mean Absolute Percentage Error
- **R²**: Coefficient of Determination

## Training Data
- **Time Period**: Last 2 years of historical data
- **Granularity**: Daily
- **Coverage**: 50+ products
- **Total Records**: 30,000+

## Model Assumptions
1. Historical patterns continue into the future
2. Demand is influenced by seasonal and temporal patterns
3. Data is stationary or can be made stationary through differencing
4. Extreme outliers are anomalies and should be handled separately

## Limitations
- Poor performance during demand shocks or crises
- Assumes stable business environment
- May underestimate extreme values
- Requires retraining quarterly

## Retraining Schedule
- **Frequency**: Weekly
- **Data Window**: Last 2 years
- **Hyperparameter Tuning**: Monthly
- **Model Evaluation**: Daily

## Production Details
- **Model Size**: ~50MB
- **Inference Time**: ~100ms per prediction
- **Batch Inference**: Supported (1000 records in ~5 seconds)
- **API Endpoint**: `/predict` (POST)

## Monitoring
- **Drift Detection**: Weekly
- **Performance Degradation**: Monitored daily
- **Accuracy Target**: > 90% MAPE
- **Alert Threshold**: > 15% MAPE

## Contact
For questions or issues, contact the data science team.
