"""
Database connection utilities.
"""

from typing import Optional
import pandas as pd
from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine
from src.utils.config import settings
from src.utils.logger import log


class DatabaseConnector:
    """Handle database connections and operations."""
    
    def __init__(self, database_url: Optional[str] = None):
        """
        Initialize database connector.
        
        Args:
            database_url: Database connection URL. If None, uses settings.
        """
        self.database_url = database_url or settings.DATABASE_URL
        self._engine: Optional[Engine] = None
    
    @property
    def engine(self) -> Engine:
        """Get or create database engine."""
        if self._engine is None:
            self._engine = create_engine(self.database_url)
            log.info(f"Connected to database: {settings.DB_NAME}")
        return self._engine
    
    def execute_query(self, query: str) -> pd.DataFrame:
        """
        Execute SQL query and return results as DataFrame.
        
        Args:
            query: SQL query string
            
        Returns:
            Query results as DataFrame
        """
        try:
            df = pd.read_sql(query, self.engine)
            log.info(f"Query executed successfully. Rows returned: {len(df)}")
            return df
        except Exception as e:
            log.error(f"Query execution failed: {str(e)}")
            raise
    
    def load_table(self, table_name: str, limit: Optional[int] = None) -> pd.DataFrame:
        """
        Load entire table into DataFrame.
        
        Args:
            table_name: Name of table to load
            limit: Optional row limit
            
        Returns:
            Table data as DataFrame
        """
        query = f"SELECT * FROM {table_name}"
        if limit:
            query += f" LIMIT {limit}"
        
        return self.execute_query(query)
    
    def save_dataframe(
        self, 
        df: pd.DataFrame, 
        table_name: str, 
        if_exists: str = "replace"
    ) -> None:
        """
        Save DataFrame to database table.
        
        Args:
            df: DataFrame to save
            table_name: Target table name
            if_exists: How to behave if table exists ('fail', 'replace', 'append')
        """
        try:
            df.to_sql(table_name, self.engine, if_exists=if_exists, index=False)
            log.info(f"Saved {len(df)} rows to table '{table_name}'")
        except Exception as e:
            log.error(f"Failed to save DataFrame: {str(e)}")
            raise
    
    def table_exists(self, table_name: str) -> bool:
        """Check if table exists in database."""
        query = text("""
            SELECT EXISTS (
                SELECT FROM information_schema.tables 
                WHERE table_name = :table_name
            )
        """)
        with self.engine.connect() as conn:
            result = conn.execute(query, {"table_name": table_name})
            return result.scalar()
    
    def close(self) -> None:
        """Close database connection."""
        if self._engine:
            self._engine.dispose()
            log.info("Database connection closed")


# Global database connector instance
db = DatabaseConnector()