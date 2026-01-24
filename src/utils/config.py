"""
Configuration management module.
Handles loading and managing configuration from files and environment variables.
"""

import os
import logging
from typing import Dict, Any
import yaml
import json

logger = logging.getLogger(__name__)


class ConfigManager:
    """Manage application configuration"""
    
    def __init__(self, config_path: str):
        """Initialize configuration manager"""
        self.config_path = config_path
        self.config: Dict[str, Any] = {}
        self.load_config()
        
    def load_config(self) -> None:
        """Load configuration from file"""
        logger.info(f"Loading configuration from {self.config_path}")
        
        if self.config_path.endswith('.yaml') or self.config_path.endswith('.yml'):
            with open(self.config_path, 'r') as f:
                self.config = yaml.safe_load(f)
        elif self.config_path.endswith('.json'):
            with open(self.config_path, 'r') as f:
                self.config = json.load(f)
        else:
            logger.error(f"Unsupported config format: {self.config_path}")
        
        # Override with environment variables
        self._load_env_overrides()
    
    def _load_env_overrides(self) -> None:
        """Load configuration overrides from environment variables"""
        prefix = 'SC_MLOPS_'
        
        for key, value in os.environ.items():
            if key.startswith(prefix):
                config_key = key[len(prefix):].lower()
                self.config[config_key] = value
                logger.info(f"Loaded environment override: {config_key}")
    
    def get(self, key: str, default: Any = None) -> Any:
        """Get configuration value"""
        return self.config.get(key, default)
    
    def get_nested(self, path: str, default: Any = None) -> Any:
        """Get nested configuration value"""
        keys = path.split('.')
        value = self.config
        
        for key in keys:
            if isinstance(value, dict):
                value = value.get(key)
            else:
                return default
        
        return value if value is not None else default
