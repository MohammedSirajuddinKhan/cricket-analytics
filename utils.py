"""
Utility functions for Cricket Player Trends Analyzer
Provides logging, file handling, and configuration utilities
"""

import os
import json
import logging
import random
import time
from typing import Dict, List, Any, Optional
from datetime import datetime
from pathlib import Path


def setup_logging(log_level: str = "INFO") -> logging.Logger:
    """
    Configure application-wide logging with file and console handlers
    
    Args:
        log_level: Logging level (DEBUG, INFO, WARNING, ERROR)
        
    Returns:
        Configured logger instance
    """
    # Create logs directory if it doesn't exist
    log_dir = Path("logs")
    log_dir.mkdir(exist_ok=True)
    
    # Configure logging format
    log_format = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    date_format = '%Y-%m-%d %H:%M:%S'
    
    # Create logger
    logger = logging.getLogger("CricketAnalyzer")
    logger.setLevel(getattr(logging, log_level.upper()))
    
    # Remove existing handlers to avoid duplicates
    logger.handlers.clear()
    
    # File handler
    log_file = log_dir / f"app_{datetime.now().strftime('%Y%m%d')}.log"
    file_handler = logging.FileHandler(log_file, encoding='utf-8')
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(logging.Formatter(log_format, date_format))
    
    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(getattr(logging, log_level.upper()))
    console_handler.setFormatter(logging.Formatter(log_format, date_format))
    
    # Add handlers
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
    
    return logger


def ensure_directory(path: str) -> Path:
    """
    Ensure directory exists, create if not
    
    Args:
        path: Directory path to create
        
    Returns:
        Path object
    """
    dir_path = Path(path)
    dir_path.mkdir(parents=True, exist_ok=True)
    return dir_path


def save_json(data: Any, filepath: str, logger: Optional[logging.Logger] = None) -> bool:
    """
    Save data to JSON file with error handling
    
    Args:
        data: Data to save
        filepath: Target file path
        logger: Logger instance
        
    Returns:
        True if successful, False otherwise
    """
    try:
        ensure_directory(os.path.dirname(filepath))
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        if logger:
            logger.info(f"Saved JSON to {filepath}")
        return True
    except Exception as e:
        if logger:
            logger.error(f"Failed to save JSON to {filepath}: {e}")
        return False


def load_json(filepath: str, logger: Optional[logging.Logger] = None) -> Optional[Any]:
    """
    Load data from JSON file with error handling
    
    Args:
        filepath: Source file path
        logger: Logger instance
        
    Returns:
        Loaded data or None if failed
    """
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)
        if logger:
            logger.info(f"Loaded JSON from {filepath}")
        return data
    except FileNotFoundError:
        if logger:
            logger.warning(f"File not found: {filepath}")
        return None
    except Exception as e:
        if logger:
            logger.error(f"Failed to load JSON from {filepath}: {e}")
        return None


def get_random_user_agent() -> str:
    """
    Get random user agent string for web scraping
    
    Returns:
        User agent string
    """
    user_agents = [
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36',
        'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:121.0) Gecko/20100101 Firefox/121.0'
    ]
    return random.choice(user_agents)


def random_delay(min_seconds: float = 2.0, max_seconds: float = 5.0) -> None:
    """
    Add random delay between requests to avoid rate limiting
    
    Args:
        min_seconds: Minimum delay in seconds
        max_seconds: Maximum delay in seconds
    """
    delay = random.uniform(min_seconds, max_seconds)
    time.sleep(delay)


def retry_on_failure(func, retries: int = 3, delay: float = 2.0, 
                    logger: Optional[logging.Logger] = None):
    """
    Decorator for retrying functions on failure
    
    Args:
        func: Function to retry
        retries: Number of retry attempts
        delay: Delay between retries in seconds
        logger: Logger instance
        
    Returns:
        Function result or None if all retries failed
    """
    def wrapper(*args, **kwargs):
        for attempt in range(retries):
            try:
                return func(*args, **kwargs)
            except Exception as e:
                if logger:
                    logger.warning(f"Attempt {attempt + 1}/{retries} failed: {e}")
                if attempt < retries - 1:
                    time.sleep(delay)
                else:
                    if logger:
                        logger.error(f"All {retries} attempts failed for {func.__name__}")
                    return None
        return None
    return wrapper


def validate_dataframe_columns(df, required_columns: List[str], 
                               logger: Optional[logging.Logger] = None) -> bool:
    """
    Validate that DataFrame contains required columns
    
    Args:
        df: pandas DataFrame
        required_columns: List of required column names
        logger: Logger instance
        
    Returns:
        True if valid, False otherwise
    """
    missing_columns = set(required_columns) - set(df.columns)
    if missing_columns:
        if logger:
            logger.error(f"Missing required columns: {missing_columns}")
        return False
    return True


def get_timestamp() -> str:
    """
    Get current timestamp string for file naming
    
    Returns:
        Timestamp string in YYYYMMDD_HHMMSS format
    """
    return datetime.now().strftime("%Y%m%d_%H%M%S")


def format_number(value: float, decimals: int = 2) -> str:
    """
    Format number with specified decimal places
    
    Args:
        value: Number to format
        decimals: Number of decimal places
        
    Returns:
        Formatted string
    """
    try:
        return f"{float(value):.{decimals}f}"
    except (ValueError, TypeError):
        return "N/A"


class Config:
    """Configuration class for application settings"""
    
    # Scraping settings
    SCRAPE_DELAY_MIN = 2.0
    SCRAPE_DELAY_MAX = 5.0
    SCRAPE_RETRIES = 3
    SCRAPE_TIMEOUT = 30
    
    # File paths
    DATA_RAW = "data/raw"
    DATA_PROCESSED = "data/processed"
    DATA_SAMPLE = "data/sample"
    OUTPUTS = "outputs"
    LOGS = "logs"
    
    # ESPN Cricinfo base URLs
    CRICINFO_BASE = "https://www.espncricinfo.com"
    CRICINFO_RECORDS = f"{CRICINFO_BASE}/records"
    
    # Analysis settings
    ROLLING_WINDOW = 5
    FORM_WEIGHTS = {
        'runs': 0.4,
        'strike_rate': 0.3,
        'average': 0.2,
        'recent': 0.1
    }
    
    # ML settings
    TRAIN_TEST_SPLIT = 0.8
    RANDOM_STATE = 42
    N_CLUSTERS = 4
    
    # Power BI export columns
    POWERBI_COLUMNS = [
        'PlayerID', 'Name', 'Team', 'Matches', 'Runs', 'Balls', 
        'StrikeRate', 'Average', 'Economy', 'FormScore', 
        'Cluster', 'PredictedRuns'
    ]
