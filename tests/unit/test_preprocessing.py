"""Unit tests for data preprocessing"""

import pytest
import numpy as np
import pandas as pd
from src.data.preprocessing import DataPreprocessor


class TestDataPreprocessing:
    """Test data preprocessing functions"""
    
    @pytest.fixture
    def sample_data(self):
        """Create sample data with missing values"""
        data = pd.DataFrame({
            'col_1': [1, 2, np.nan, 4, 5],
            'col_2': [10, np.nan, 30, 40, 50],
            'col_3': [100, 200, 300, 400, 500]
        })
        return data
    
    def test_missing_values_mean(self, sample_data):
        """Test mean imputation"""
        preprocessor = DataPreprocessor({})
        result = preprocessor.handle_missing_values(sample_data, strategy='mean')
        assert result.isnull().sum().sum() == 0
    
    def test_remove_outliers(self, sample_data):
        """Test outlier removal"""
        preprocessor = DataPreprocessor({})
        result = preprocessor.remove_outliers(sample_data, threshold=3.0)
        assert len(result) <= len(sample_data)
    
    def test_normalize_features(self, sample_data):
        """Test feature normalization"""
        preprocessor = DataPreprocessor({})
        result, scaler_info = preprocessor.normalize_features(sample_data)
        assert result.shape == sample_data.shape
