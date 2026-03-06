"""
Unit Tests for Cricket Player Trends Analyzer
Tests core functionality of scraper, analyzer, and predictor modules
"""

import unittest
import pandas as pd
import numpy as np
import os
import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils import (
    setup_logging, ensure_directory, save_json, load_json,
    get_random_user_agent, validate_dataframe_columns, Config
)
from scraper import CricketScraper
from analyzer import CricketAnalyzer
from predictor import PerformancePredictor


class TestUtils(unittest.TestCase):
    """Test utility functions"""
    
    def test_setup_logging(self):
        """Test logger creation"""
        logger = setup_logging("INFO")
        self.assertIsNotNone(logger)
        self.assertEqual(logger.name, "CricketAnalyzer")
    
    def test_ensure_directory(self):
        """Test directory creation"""
        test_dir = "test_temp_dir"
        path = ensure_directory(test_dir)
        self.assertTrue(path.exists())
        # Cleanup
        path.rmdir()
    
    def test_json_operations(self):
        """Test JSON save and load"""
        test_data = {"test": "data", "value": 123}
        test_file = "test_temp.json"
        
        # Save
        success = save_json(test_data, test_file)
        self.assertTrue(success)
        
        # Load
        loaded_data = load_json(test_file)
        self.assertEqual(loaded_data, test_data)
        
        # Cleanup
        if Path(test_file).exists():
            Path(test_file).unlink()
    
    def test_random_user_agent(self):
        """Test user agent generation"""
        ua = get_random_user_agent()
        self.assertIsInstance(ua, str)
        self.assertGreater(len(ua), 0)
        self.assertIn("Mozilla", ua)
    
    def test_validate_dataframe_columns(self):
        """Test DataFrame column validation"""
        df = pd.DataFrame({
            'name': ['Player1', 'Player2'],
            'runs': [100, 200],
            'average': [50.0, 40.0]
        })
        
        # Valid columns
        self.assertTrue(validate_dataframe_columns(df, ['name', 'runs']))
        
        # Invalid columns
        self.assertFalse(validate_dataframe_columns(df, ['name', 'missing_col']))


class TestScraper(unittest.TestCase):
    """Test web scraper functionality"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.logger = setup_logging("ERROR")  # Suppress logs during tests
        self.scraper = CricketScraper(use_selenium=False, logger=self.logger)
    
    def tearDown(self):
        """Clean up after tests"""
        if self.scraper:
            self.scraper.close()
    
    def test_scraper_initialization(self):
        """Test scraper initializes correctly"""
        self.assertIsNotNone(self.scraper)
        self.assertFalse(self.scraper.use_selenium)
        self.assertIsNotNone(self.scraper.session)
    
    def test_scrape_player_stats(self):
        """Test player stats scraping (generates sample data)"""
        stats = self.scraper.scrape_player_stats("Virat Kohli")
        
        self.assertIsNotNone(stats)
        self.assertIn('name', stats)
        self.assertIn('runs', stats)
        self.assertIn('strike_rate', stats)
        self.assertEqual(stats['name'], "Virat Kohli")
    
    def test_scrape_top_players(self):
        """Test scraping multiple players"""
        players_data = self.scraper.scrape_top_players(num_players=5)
        
        self.assertIsInstance(players_data, list)
        self.assertEqual(len(players_data), 5)
        self.assertIn('name', players_data[0])
    
    def test_save_to_csv(self):
        """Test CSV export functionality"""
        test_data = [
            {'name': 'Player1', 'runs': 100, 'average': 50.0},
            {'name': 'Player2', 'runs': 200, 'average': 40.0}
        ]
        
        # Ensure data directory exists
        ensure_directory(Config.DATA_RAW)
        
        success = self.scraper.save_to_csv(test_data, "test_players.csv")
        self.assertTrue(success)
        
        # Verify file exists
        file_path = f"{Config.DATA_RAW}/test_players.csv"
        self.assertTrue(Path(file_path).exists())
        
        # Cleanup
        if Path(file_path).exists():
            Path(file_path).unlink()


class TestAnalyzer(unittest.TestCase):
    """Test data analyzer functionality"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.logger = setup_logging("ERROR")
        self.analyzer = CricketAnalyzer(logger=self.logger)
        
        # Create sample DataFrame
        self.sample_df = pd.DataFrame({
            'player_id': ['P001', 'P002', 'P003'],
            'name': ['Player1', 'Player2', 'Player3'],
            'team': ['MI', 'CSK', 'RCB'],
            'matches': [50, 60, 45],
            'runs': [2000, 2500, 1800],
            'balls': [1500, 1800, 1400],
            'average': [45.0, 50.0, 42.0],
            'strike_rate': [133.33, 138.89, 128.57],
            'fifties': [15, 18, 12],
            'hundreds': [3, 5, 2],
            'fours': [200, 250, 180],
            'sixes': [80, 100, 70],
            'wickets': [0, 0, 0],
            'economy': [0.0, 0.0, 0.0],
            'series': ['IPL', 'IPL', 'IPL'],
            'year': [2024, 2024, 2024]
        })
        
        self.analyzer.df = self.sample_df
    
    def test_clean_data(self):
        """Test data cleaning"""
        cleaned_df = self.analyzer.clean_data()
        
        self.assertIsNotNone(cleaned_df)
        self.assertEqual(len(cleaned_df), 3)
        # Check no NaN values in numeric columns
        self.assertFalse(cleaned_df[['runs', 'average']].isnull().any().any())
    
    def test_compute_features(self):
        """Test feature engineering"""
        df_features = self.analyzer.compute_features(self.sample_df)
        
        # Check new features exist
        self.assertIn('boundary_pct', df_features.columns)
        self.assertIn('form_index', df_features.columns)
        self.assertIn('player_type', df_features.columns)
        
        # Validate boundary_pct calculation
        self.assertTrue((df_features['boundary_pct'] >= 0).all())
        self.assertTrue((df_features['boundary_pct'] <= 100).all())
    
    def test_compute_rolling_stats(self):
        """Test rolling statistics calculation"""
        df_rolling = self.analyzer.compute_rolling_stats(self.sample_df, window=2)
        
        # Check rolling columns exist
        rolling_cols = [col for col in df_rolling.columns if 'rolling' in col]
        self.assertGreater(len(rolling_cols), 0)
    
    def test_perform_clustering(self):
        """Test K-Means clustering"""
        df_features = self.analyzer.compute_features(self.sample_df)
        df_cluster = self.analyzer.perform_clustering(df_features, n_clusters=2)
        
        # Check cluster column exists
        self.assertIn('cluster', df_cluster.columns)
        self.assertIn('cluster_name', df_cluster.columns)
        
        # Validate cluster assignments
        unique_clusters = df_cluster['cluster'].unique()
        self.assertLessEqual(len(unique_clusters), 2)


class TestPredictor(unittest.TestCase):
    """Test performance predictor functionality"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.logger = setup_logging("ERROR")
        self.predictor = PerformancePredictor(logger=self.logger)
        
        # Create enhanced sample DataFrame
        self.sample_df = pd.DataFrame({
            'name': ['Player1', 'Player2', 'Player3', 'Player4', 'Player5'],
            'team': ['MI', 'CSK', 'RCB', 'KKR', 'DC'],
            'matches': [50, 60, 45, 55, 48],
            'innings': [48, 58, 44, 53, 47],
            'runs': [2000, 2500, 1800, 2200, 1900],
            'balls': [1500, 1800, 1400, 1600, 1450],
            'average': [45.0, 50.0, 42.0, 46.0, 44.0],
            'strike_rate': [133.33, 138.89, 128.57, 137.5, 131.0],
            'fifties': [15, 18, 12, 16, 14],
            'hundreds': [3, 5, 2, 4, 3],
            'fours': [200, 250, 180, 220, 190],
            'sixes': [80, 100, 70, 90, 75],
            'wickets': [0, 0, 0, 5, 0],
            'economy': [0.0, 0.0, 0.0, 7.5, 0.0],
            'boundary_pct': [56.0, 58.0, 54.0, 57.0, 55.0],
            'form_index': [0.75, 0.85, 0.68, 0.78, 0.72],
            'consistency': [85.0, 88.0, 82.0, 86.0, 84.0],
            'impact_rating': [20.0, 25.0, 18.0, 22.15, 19.0]
        })
    
    def test_prepare_features(self):
        """Test feature preparation"""
        X, y = self.predictor.prepare_features(self.sample_df)
        
        self.assertIsInstance(X, pd.DataFrame)
        self.assertIsInstance(y, pd.Series)
        self.assertEqual(len(X), len(y))
        self.assertGreater(len(self.predictor.feature_names), 0)
    
    def test_train_model(self):
        """Test model training"""
        X, y = self.predictor.prepare_features(self.sample_df)
        metrics = self.predictor.train_model(X, y, test_size=0.2)
        
        self.assertIsNotNone(self.predictor.model)
        self.assertIn('test_r2', metrics)
        self.assertIn('train_mae', metrics)
        self.assertIsInstance(metrics['test_r2'], float)
    
    def test_predict(self):
        """Test prediction functionality"""
        X, y = self.predictor.prepare_features(self.sample_df)
        self.predictor.train_model(X, y)
        
        predictions = self.predictor.predict(X)
        
        self.assertIsNotNone(predictions)
        self.assertEqual(len(predictions), len(X))
        self.assertTrue(all(predictions >= 0))  # Runs should be non-negative
    
    def test_add_advanced_features(self):
        """Test advanced feature engineering"""
        df_enhanced = self.predictor.add_advanced_features(self.sample_df)
        
        # Check new features
        self.assertIn('runs_per_match', df_enhanced.columns)
        self.assertIn('momentum', df_enhanced.columns)
        self.assertIn('experience_factor', df_enhanced.columns)
    
    def test_generate_dream_team(self):
        """Test dream team generation"""
        X, y = self.predictor.prepare_features(self.sample_df)
        self.predictor.train_model(X, y)
        
        predictions_df = self.predictor.predict_next_performance(self.sample_df)
        dream_team = self.predictor.generate_dream_team(predictions_df, team_size=3)
        
        self.assertEqual(len(dream_team), 3)
        self.assertIn('position', dream_team.columns)
        self.assertIn('role', dream_team.columns)


class TestIntegration(unittest.TestCase):
    """Integration tests for full pipeline"""
    
    def test_sample_data_exists(self):
        """Test that sample data file exists"""
        sample_file = Path(Config.DATA_SAMPLE) / "sample_data.csv"
        self.assertTrue(sample_file.exists(), f"Sample data not found at {sample_file}")
    
    def test_load_sample_data(self):
        """Test loading sample data"""
        sample_file = Path(Config.DATA_SAMPLE) / "sample_data.csv"
        df = pd.read_csv(sample_file)
        
        self.assertGreater(len(df), 0)
        self.assertIn('name', df.columns)
        self.assertIn('runs', df.columns)
        self.assertIn('strike_rate', df.columns)
    
    def test_directories_exist(self):
        """Test that required directories exist"""
        required_dirs = [
            Config.DATA_RAW,
            Config.DATA_PROCESSED,
            Config.DATA_SAMPLE,
            Config.OUTPUTS,
            Config.LOGS
        ]
        
        for directory in required_dirs:
            path = Path(directory)
            self.assertTrue(path.exists(), f"Directory not found: {directory}")


def run_tests():
    """Run all tests with verbose output"""
    # Create test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add all test classes
    suite.addTests(loader.loadTestsFromTestCase(TestUtils))
    suite.addTests(loader.loadTestsFromTestCase(TestScraper))
    suite.addTests(loader.loadTestsFromTestCase(TestAnalyzer))
    suite.addTests(loader.loadTestsFromTestCase(TestPredictor))
    suite.addTests(loader.loadTestsFromTestCase(TestIntegration))
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Return exit code
    return 0 if result.wasSuccessful() else 1


if __name__ == '__main__':
    sys.exit(run_tests())
