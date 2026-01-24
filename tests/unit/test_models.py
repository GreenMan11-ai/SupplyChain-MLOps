"""Unit tests for models"""

import pytest
import numpy as np
import pandas as pd
from src.models.demand_forecasting import LSTMDemandForecaster, XGBoostDemandForecaster


class TestDemandForecasting:
    """Test demand forecasting models"""
    
    @pytest.fixture
    def sample_data(self):
        """Create sample training data"""
        X = pd.DataFrame({
            'feature_1': np.random.randn(100),
            'feature_2': np.random.randn(100),
            'feature_3': np.random.randn(100),
        })
        y = pd.Series(np.random.poisson(50, 100))
        return X, y
    
    def test_lstm_training(self, sample_data):
        """Test LSTM model training"""
        X, y = sample_data
        model = LSTMDemandForecaster({'hidden_units': 64})
        model.fit(X, y)
        assert model.is_trained
    
    def test_xgboost_training(self, sample_data):
        """Test XGBoost model training"""
        X, y = sample_data
        model = XGBoostDemandForecaster({'n_estimators': 100})
        model.fit(X, y)
        assert model.is_trained
    
    def test_lstm_prediction(self, sample_data):
        """Test LSTM predictions"""
        X, y = sample_data
        model = LSTMDemandForecaster({'hidden_units': 64})
        model.fit(X, y)
        predictions = model.predict(X[:10])
        assert predictions.shape[0] == 10
