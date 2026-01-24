"""
Model performance monitoring.
Tracks model performance degradation over time.
"""

import logging
from typing import Dict, Any, List
import pandas as pd

logger = logging.getLogger(__name__)


class PerformanceMonitor:
    """Monitor model performance"""
    
    def __init__(self, baseline_metrics: Dict[str, float]):
        """Initialize performance monitor"""
        self.baseline_metrics = baseline_metrics
        self.historical_metrics: List[Dict] = []
        
    def record_metrics(self, metrics: Dict[str, float], timestamp: str) -> None:
        """Record performance metrics"""
        logger.info(f"Recording metrics at {timestamp}")
        
        metrics_with_time = {'timestamp': timestamp}
        metrics_with_time.update(metrics)
        self.historical_metrics.append(metrics_with_time)
    
    def detect_performance_degradation(self, threshold: float = 0.1) -> Dict[str, Any]:
        """Detect significant performance degradation"""
        logger.info("Checking for performance degradation")
        
        if not self.historical_metrics:
            return {}
        
        latest_metrics = self.historical_metrics[-1]
        degradation = {}
        
        for metric_name, baseline_value in self.baseline_metrics.items():
            if metric_name in latest_metrics:
                current_value = latest_metrics[metric_name]
                change = (baseline_value - current_value) / baseline_value
                
                if abs(change) > threshold:
                    degradation[metric_name] = {
                        'baseline': baseline_value,
                        'current': current_value,
                        'change_percent': change * 100,
                        'alert': True
                    }
        
        return degradation
    
    def get_metrics_history(self, days: int = 30) -> pd.DataFrame:
        """Get historical metrics"""
        logger.info(f"Getting metrics history for last {days} days")
        return pd.DataFrame(self.historical_metrics)
