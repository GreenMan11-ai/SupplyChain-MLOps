"""
Base model class for all supply chain models.
Defines the interface and common functionality.
"""

from abc import ABC, abstractmethod
import logging
from typing import Dict, Any, Tuple
import numpy as np
import pandas as pd

logger = logging.getLogger(__name__)


class BaseModel(ABC):
    """Abstract base class for all supply chain models"""
    
    def __init__(self, config: Dict[str, Any]):
        """Initialize base model"""
        self.config = config
        self.model = None
        self.is_trained = False
        
    @abstractmethod
    def fit(self, X: pd.DataFrame, y: pd.Series) -> None:
        """Train the model"""
        pass
    
    @abstractmethod
    def predict(self, X: pd.DataFrame) -> np.ndarray:
        """Make predictions"""
        pass
    
    def score(self, X: pd.DataFrame, y: pd.Series) -> float:
        """Evaluate model performance"""
        predictions = self.predict(X)
        # Implementation of scoring metric
        return 0.0
    
    def save_model(self, path: str) -> None:
        """Save model to disk"""
        logger.info(f"Saving model to {path}")
        # Implementation here
        pass
    
    def load_model(self, path: str) -> None:
        """Load model from disk"""
        logger.info(f"Loading model from {path}")
        # Implementation here
        pass
    
    def get_feature_importance(self) -> Dict[str, float]:
        """Get feature importance scores"""
        return {}
