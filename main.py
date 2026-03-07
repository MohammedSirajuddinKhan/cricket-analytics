"""
Cricket Player Trends Analyzer - Main CLI Application
Orchestrates scraping, analysis, prediction, and export pipeline
"""

import argparse
import sys
import pandas as pd
from pathlib import Path
from datetime import datetime

from utils import setup_logging, ensure_directory, save_json, Config
from scraper import CricketScraper
from analyzer import CricketAnalyzer
from predictor import PerformancePredictor
from powerbi_launcher import PowerBILauncher


class CricketPlayerTrendsAnalyzer:
    """
    Main application class orchestrating the complete analysis pipeline
    """
    
    def __init__(self, log_level: str = "INFO"):
        """
        Initialize the analyzer application
        
        Args:
            log_level: Logging level (DEBUG, INFO, WARNING, ERROR)
        """
        self.logger = setup_logging(log_level)
        self.logger.info("=" * 70)
        self.logger.info("Cricket Player Trends Analyzer - Initialized")
        self.logger.info("=" * 70)
        
        # Initialize components
        self.scraper = None
        self.analyzer = None
        self.predictor = None
        self.powerbi_launcher = PowerBILauncher(logger=self.logger)
        
        # Ensure directories exist
        self._setup_directories()
    
    def _setup_directories(self) -> None:
        """Create necessary directories"""
        directories = [
            Config.DATA_RAW,
            Config.DATA_PROCESSED,
            Config.DATA_SAMPLE,
            Config.OUTPUTS,
            Config.LOGS
        ]
        
        for directory in directories:
            ensure_directory(directory)
        
        self.logger.info("Project directories verified")
    
    def scrape_data(self, series: str = "IPL2024", num_players: int = 50,
                   use_selenium: bool = False) -> bool:
        """
        Scrape cricket data from ESPN Cricinfo
        
        Args:
            series: Series name (e.g., IPL2024, T20WC2024)
            num_players: Number of top players to scrape
            use_selenium: Use Selenium for dynamic content
            
        Returns:
            True if successful
        """
        self.logger.info(f"Starting data scraping for {series}...")
        
        try:
            # Initialize scraper with REAL-TIME DATA enabled
            self.scraper = CricketScraper(
                use_selenium=use_selenium,
                headless=True,
                use_real_data=True,  # ✅ REAL-TIME DATA ENABLED
                logger=self.logger
            )
            
            # Scrape data
            players_data = self.scraper.scrape_top_players(
                num_players=num_players,
                series=series
            )
            
            if not players_data:
                self.logger.error("No data scraped")
                return False
            
            # Save raw data
            output_file = f"{series}_raw.csv"
            success = self.scraper.save_to_csv(players_data, output_file)
            
            # Also save as JSON
            json_file = f"{Config.DATA_RAW}/{series}_raw.json"
            save_json(players_data, json_file, self.logger)
            
            self.logger.info(f"Scraped {len(players_data)} players successfully")
            
            return success
            
        except Exception as e:
            self.logger.error(f"Scraping failed: {e}")
            return False
        finally:
            if self.scraper:
                self.scraper.close()
    
    def scrape_multiple_series(self, series_list: list, num_players: int = 50) -> bool:
        """
        Scrape data for multiple series
        
        Args:
            series_list: List of series names
            num_players: Number of players per series
            
        Returns:
            True if all successful
        """
        self.logger.info(f"Scraping {len(series_list)} series...")
        
        all_success = True
        for series in series_list:
            success = self.scrape_data(series, num_players)
            if not success:
                all_success = False
        
        # Combine all scraped data
        if all_success:
            self._combine_scraped_data(series_list)
        
        return all_success
    
    def _combine_scraped_data(self, series_list: list) -> None:
        """Combine multiple series data into one file"""
        try:
            combined_df = pd.DataFrame()
            
            for series in series_list:
                file_path = f"{Config.DATA_RAW}/{series}_raw.csv"
                if Path(file_path).exists():
                    df = pd.read_csv(file_path)
                    combined_df = pd.concat([combined_df, df], ignore_index=True)
            
            if not combined_df.empty:
                output_path = f"{Config.DATA_RAW}/all_players_raw.csv"
                combined_df.to_csv(output_path, index=False)
                self.logger.info(f"Combined data saved to {output_path}")
        
        except Exception as e:
            self.logger.error(f"Failed to combine data: {e}")
    
    def analyze_data(self, input_file: str = None) -> bool:
        """
        Analyze and process cricket data
        
        Args:
            input_file: Input CSV file path (if None, uses default)
            
        Returns:
            True if successful
        """
        self.logger.info("Starting data analysis...")
        
        try:
            # Initialize analyzer
            self.analyzer = CricketAnalyzer(logger=self.logger)
            
            # Use default input if not specified
            if input_file is None:
                input_file = f"{Config.DATA_RAW}/all_players_raw.csv"
                
                # If combined file doesn't exist, check for sample data
                if not Path(input_file).exists():
                    sample_file = f"{Config.DATA_SAMPLE}/sample_data.csv"
                    if Path(sample_file).exists():
                        input_file = sample_file
                        self.logger.info("Using sample data for analysis")
                    else:
                        self.logger.error(f"No data file found at {input_file}")
                        return False
            
            # Run analysis pipeline
            processed_df = self.analyzer.analyze_and_process(
                input_file=input_file,
                output_file="player_stats.csv"
            )
            
            if processed_df is None:
                return False
            
            # Generate visualizations
            self.analyzer.generate_visualizations(Config.OUTPUTS)
            
            self.logger.info("Data analysis completed successfully")
            return True
            
        except Exception as e:
            self.logger.error(f"Analysis failed: {e}")
            return False
    
    def predict_performance(self) -> bool:
        """
        Predict player performance using ML
        
        Returns:
            True if successful
        """
        self.logger.info("Starting performance prediction...")
        
        try:
            # Initialize predictor
            self.predictor = PerformancePredictor(logger=self.logger)
            
            # Load processed data
            processed_file = f"{Config.DATA_PROCESSED}/player_stats.csv"
            if not Path(processed_file).exists():
                self.logger.error(f"Processed data not found: {processed_file}")
                self.logger.info("Please run --analyze first")
                return False
            
            df = self.predictor.load_data(processed_file)
            if df is None:
                return False
            
            # Enhance features
            df_enhanced = self.predictor.add_advanced_features(df)
            
            # Prepare and train
            X, y = self.predictor.prepare_features(df_enhanced)
            metrics = self.predictor.train_model(X, y)
            
            # Save metrics
            save_json(metrics, f"{Config.OUTPUTS}/model_metrics.json", self.logger)
            
            # Generate predictions
            predictions_df = self.predictor.predict_next_performance(df_enhanced)
            
            # Save predictions
            predictions_df.to_csv(f"{Config.OUTPUTS}/predictions.csv", index=False)
            
            # Generate Dream Team
            dream_team = self.predictor.generate_dream_team(predictions_df)
            dream_team.to_csv(f"{Config.OUTPUTS}/dream_team.csv", index=False)
            
            # Create visualizations
            self.predictor.plot_feature_importance()
            self.predictor.plot_prediction_analysis(predictions_df)
            
            # Save model
            self.predictor.save_model()
            
            self.logger.info("Performance prediction completed successfully")
            return True
            
        except Exception as e:
            self.logger.error(f"Prediction failed: {e}")
            return False
    
    def export_powerbi(self, open_dashboard: bool = True) -> bool:
        """
        Export data files and optionally open web dashboard
        
        Args:
            open_dashboard: Whether to auto-open the dashboard
            
        Returns:
            True if successful
        """
        self.logger.info("Exporting data files...")
        
        try:
            # Load processed data
            processed_file = f"{Config.DATA_PROCESSED}/player_stats.csv"
            predictions_file = f"{Config.OUTPUTS}/predictions.csv"
            
            if not Path(processed_file).exists():
                self.logger.error("No processed data found. Run --analyze first")
                return False
            
            # Load data
            df_processed = pd.read_csv(processed_file)
            
            # Create players.csv for Power BI
            players_df = df_processed[[
                'player_id', 'name', 'team', 'player_type', 'matches', 'runs', 'balls',
                'strike_rate', 'average', 'form_index'
            ]].copy()
            players_df.columns = [
                'PlayerID', 'Name', 'Team', 'Role', 'Matches', 'Runs', 'Balls',
                'StrikeRate', 'Average', 'FormScore'
            ]
            
            # Add cluster if available
            if 'cluster' in df_processed.columns:
                players_df['Cluster'] = df_processed['cluster']
            
            # Save players file
            players_df.to_csv(f"{Config.OUTPUTS}/players.csv", index=False)
            self.logger.info("Created players.csv")
            
            # Create trends.csv (time series data)
            if 'year' in df_processed.columns:
                trends_df = df_processed[[
                    'player_id', 'name', 'year', 'runs', 'strike_rate', 'form_index'
                ]].copy()
                trends_df['Date'] = pd.to_datetime(trends_df['year'], format='%Y')
                trends_df = trends_df.melt(
                    id_vars=['player_id', 'name', 'Date'],
                    value_vars=['runs', 'strike_rate', 'form_index'],
                    var_name='Metric',
                    value_name='Value'
                )
                trends_df.columns = ['PlayerID', 'Player', 'Date', 'Metric', 'Value']
                trends_df.to_csv(f"{Config.OUTPUTS}/trends.csv", index=False)
                self.logger.info("Created trends.csv")
            
            # Copy predictions if available
            if Path(predictions_file).exists():
                predictions_df = pd.read_csv(predictions_file)
                predictions_powerbi = predictions_df[[
                    'name', 'team', 'runs', 'strike_rate', 
                    'form_index', 'predicted_runs_next_5'
                ]].copy()
                predictions_powerbi.columns = [
                    'Player', 'Team', 'CurrentRuns', 'StrikeRate',
                    'FormScore', 'PredictedRuns'
                ]
                predictions_powerbi.to_csv(
                    f"{Config.OUTPUTS}/predictions_powerbi.csv", 
                    index=False
                )
                self.logger.info("Created predictions_powerbi.csv")
            
            # Create summary statistics
            summary = {
                'total_players': len(players_df),
                'avg_strike_rate': float(players_df['StrikeRate'].mean()),
                'avg_runs': float(players_df['Runs'].mean()),
                'top_scorer': players_df.loc[players_df['Runs'].idxmax(), 'Name'],
                'export_date': datetime.now().isoformat()
            }
            save_json(summary, f"{Config.OUTPUTS}/powerbi_summary.json", self.logger)
            
            self.logger.info("Data export completed successfully")
            self.logger.info(f"Files exported to {Config.OUTPUTS}/")
            
            # Auto-open dashboard if requested
            if open_dashboard:
                self.logger.info("\n" + "=" * 70)
                self.logger.info("OPENING WEB DASHBOARD...")
                self.logger.info("=" * 70 + "\n")
                
                # Launch web dashboard in browser
                dashboard_opened = self.powerbi_launcher.launch_dashboard(
                    output_dir=Config.OUTPUTS,
                    prefer_powerbi=False
                )
                
                if dashboard_opened:
                    self.logger.info("\n✓ Dashboard opened successfully in your browser!")
                    self.logger.info("  Interactive charts and analytics are now available")
                else:
                    self.logger.warning("\n⚠ Dashboard auto-open failed")
                    self.logger.info(f"  Manually open: {Config.OUTPUTS}/cricket_dashboard.html")
            
            return True
            
        except Exception as e:
            self.logger.error(f"Data export failed: {e}")
            return False
    
    def run_full_pipeline(self, series: str = "IPL2024", 
                         num_players: int = 50,
                         open_dashboard: bool = True) -> bool:
        """
        Run complete analysis pipeline with auto-dashboard opening
        
        Args:
            series: Series name
            num_players: Number of players to analyze
            open_dashboard: Whether to auto-open dashboard
            
        Returns:
            True if successful
        """
        self.logger.info("=" * 70)
        self.logger.info("Running FULL PIPELINE")
        self.logger.info("=" * 70)
        
        # Step 1: Scrape (or use sample data)
        self.logger.info("Step 1/4: Data Collection")
        scrape_success = self.scrape_data(series, num_players)
        
        # Step 2: Analyze
        self.logger.info("Step 2/4: Data Analysis")
        analyze_success = self.analyze_data()
        if not analyze_success:
            return False
        
        # Step 3: Predict
        self.logger.info("Step 3/4: Performance Prediction")
        predict_success = self.predict_performance()
        if not predict_success:
            return False
        
        # Step 4: Export
        self.logger.info("Step 4/4: Power BI Export")
        export_success = self.export_powerbi(open_dashboard=open_dashboard)
        
        self.logger.info("=" * 70)
        if export_success:
            self.logger.info("✓ FULL PIPELINE COMPLETED SUCCESSFULLY")
            self.logger.info(f"Results available in: {Config.OUTPUTS}/")
        else:
            self.logger.warning("Pipeline completed with warnings")
        self.logger.info("=" * 70)
        
        return export_success


def main():
    """Main CLI entry point"""
    parser = argparse.ArgumentParser(
        description="Cricket Player Trends Analyzer - Final Year Project",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Run full pipeline (auto-opens dashboard)
  python main.py --all
  
  # Run without auto-opening dashboard
  python main.py --all --no-open
  
  # Run individual steps
  python main.py --scrape --series IPL2024
  python main.py --analyze
  python main.py --predict
  python main.py --export
  
  # Custom pipeline
  python main.py --scrape --analyze --predict --series IPL2025 --players 100
        """
    )
    
    # Pipeline options
    parser.add_argument('--all', action='store_true',
                       help='Run complete pipeline (scrape + analyze + predict + export)')
    parser.add_argument('--scrape', action='store_true',
                       help='Scrape data from ESPN Cricinfo')
    parser.add_argument('--analyze', action='store_true',
                       help='Analyze and process data')
    parser.add_argument('--predict', action='store_true',
                       help='Predict player performance')
    parser.add_argument('--export', action='store_true',
                       help='Export data files and open web dashboard')
    
    # Configuration options
    parser.add_argument('--series', type=str, default='IPL2024',
                       help='Series name (default: IPL2024)')
    parser.add_argument('--players', type=int, default=50,
                       help='Number of players to scrape (default: 50)')
    parser.add_argument('--selenium', action='store_true',
                       help='Use Selenium for scraping (slower but handles dynamic content)')
    parser.add_argument('--log-level', type=str, default='INFO',
                       choices=['DEBUG', 'INFO', 'WARNING', 'ERROR'],
                       help='Logging level (default: INFO)')
    parser.add_argument('--no-open', action='store_true',
                       help='Disable auto-opening of dashboard (dashboard will still be created)')
    
    args = parser.parse_args()
    
    # If no action specified, show help
    if not any([args.all, args.scrape, args.analyze, args.predict, args.export]):
        parser.print_help()
        sys.exit(1)
    
    # Initialize application
    app = CricketPlayerTrendsAnalyzer(log_level=args.log_level)
    
    try:
        # Run full pipeline
        if args.all:
            success = app.run_full_pipeline(
                args.series, 
                args.players,
                open_dashboard=not args.no_open
            )
            sys.exit(0 if success else 1)
        
        # Run individual steps
        success = True
        
        if args.scrape:
            success = app.scrape_data(
                series=args.series,
                num_players=args.players,
                use_selenium=args.selenium
            ) and success
        
        if args.analyze:
            success = app.analyze_data() and success
        
        if args.predict:
            success = app.predict_performance() and success
        
        if args.export:
            success = app.export_powerbi(open_dashboard=not args.no_open) and success
        
        sys.exit(0 if success else 1)
        
    except KeyboardInterrupt:
        app.logger.info("\nOperation cancelled by user")
        sys.exit(130)
    except Exception as e:
        app.logger.error(f"Unexpected error: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
