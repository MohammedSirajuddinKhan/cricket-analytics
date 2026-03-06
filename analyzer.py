"""
Cricket Data Analyzer
Processes player statistics, computes trends, performs clustering analysis
"""

import pandas as pd
import numpy as np
import logging
import matplotlib.pyplot as plt
import seaborn as sns
from typing import Dict, List, Optional, Tuple
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from scipy import stats
import json
from datetime import datetime

from utils import (
    setup_logging, ensure_directory, save_json, load_json,
    validate_dataframe_columns, format_number, Config
)


class CricketAnalyzer:
    """
    Analyzer class for cricket player statistics
    Handles data cleaning, feature engineering, trend analysis, and clustering
    """
    
    def __init__(self, logger: Optional[logging.Logger] = None):
        """
        Initialize analyzer
        
        Args:
            logger: Logger instance
        """
        self.logger = logger or setup_logging()
        self.df = None
        self.processed_df = None
        self.scaler = StandardScaler()
        self.kmeans = None
        
    def load_data(self, filepath: str) -> bool:
        """
        Load cricket data from CSV file
        
        Args:
            filepath: Path to CSV file
            
        Returns:
            True if successful, False otherwise
        """
        try:
            self.df = pd.read_csv(filepath)
            self.logger.info(f"Loaded {len(self.df)} records from {filepath}")
            self.logger.info(f"Columns: {list(self.df.columns)}")
            return True
        except Exception as e:
            self.logger.error(f"Failed to load data: {e}")
            return False
    
    def clean_data(self) -> pd.DataFrame:
        """
        Clean and preprocess raw cricket data
        
        Returns:
            Cleaned DataFrame
        """
        if self.df is None:
            self.logger.error("No data loaded. Call load_data() first.")
            return None
        
        self.logger.info("Starting data cleaning...")
        df_clean = self.df.copy()
        
        # Handle missing values
        numeric_cols = df_clean.select_dtypes(include=[np.number]).columns
        for col in numeric_cols:
            if df_clean[col].isnull().any():
                # Forward fill for time series data
                df_clean[col] = df_clean.groupby('name')[col].fillna(method='ffill')
                # Backward fill for remaining
                df_clean[col] = df_clean[col].fillna(method='bfill')
                # Fill any remaining with median
                df_clean[col] = df_clean[col].fillna(df_clean[col].median())
        
        # Remove duplicates
        before_count = len(df_clean)
        df_clean = df_clean.drop_duplicates(subset=['name', 'series', 'year'], keep='last')
        removed = before_count - len(df_clean)
        if removed > 0:
            self.logger.info(f"Removed {removed} duplicate records")
        
        # Ensure numeric types
        numeric_columns = ['matches', 'innings', 'runs', 'balls', 'average', 
                          'strike_rate', 'fifties', 'hundreds', 'fours', 'sixes',
                          'highest_score', 'wickets', 'economy']
        for col in numeric_columns:
            if col in df_clean.columns:
                df_clean[col] = pd.to_numeric(df_clean[col], errors='coerce').fillna(0)
        
        self.logger.info(f"Data cleaned. Final shape: {df_clean.shape}")
        return df_clean
    
    def compute_features(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Compute additional features and metrics
        
        Args:
            df: Input DataFrame
            
        Returns:
            DataFrame with additional features
        """
        self.logger.info("Computing features...")
        df_features = df.copy()
        
        # Boundary percentage
        df_features['boundary_pct'] = (
            (df_features['fours'] * 4 + df_features['sixes'] * 6) / 
            df_features['runs'].replace(0, 1)
        ) * 100
        df_features['boundary_pct'] = df_features['boundary_pct'].clip(0, 100)
        
        # Balls per boundary
        total_boundaries = df_features['fours'] + df_features['sixes']
        df_features['balls_per_boundary'] = (
            df_features['balls'] / total_boundaries.replace(0, 1)
        )
        
        # Form index (composite metric)
        df_features['form_index'] = (
            Config.FORM_WEIGHTS['runs'] * df_features['runs'] / df_features['runs'].max() +
            Config.FORM_WEIGHTS['strike_rate'] * df_features['strike_rate'] / 200 +
            Config.FORM_WEIGHTS['average'] * df_features['average'] / df_features['average'].max() +
            Config.FORM_WEIGHTS['recent'] * df_features['boundary_pct'] / 100
        )
        
        # Consistency score (inverse of coefficient of variation)
        # Simulated based on average
        df_features['consistency'] = 100 - (df_features['average'].std() / df_features['average'].mean() * 100)
        df_features['consistency'] = df_features['consistency'].clip(0, 100)
        
        # Impact rating (runs + wickets weighted)
        df_features['impact_rating'] = (
            df_features['runs'] / 100 + 
            df_features['wickets'] * 30
        )
        
        # Player type classification
        df_features['player_type'] = df_features.apply(self._classify_player_type, axis=1)
        
        self.logger.info(f"Computed {len(df_features.columns) - len(df.columns)} new features")
        return df_features
    
    def _classify_player_type(self, row: pd.Series) -> str:
        """Classify player based on stats"""
        if row['wickets'] > 20 and row['runs'] < 500:
            return 'Bowler'
        elif row['wickets'] > 10 and row['runs'] > 1000:
            return 'All-Rounder'
        elif row['strike_rate'] > 140:
            return 'Aggressive Batsman'
        elif row['average'] > 35:
            return 'Anchor Batsman'
        else:
            return 'Batsman'
    
    def compute_rolling_stats(self, df: pd.DataFrame, window: int = 5) -> pd.DataFrame:
        """
        Compute rolling statistics for trend analysis
        
        Args:
            df: Input DataFrame
            window: Rolling window size
            
        Returns:
            DataFrame with rolling statistics
        """
        self.logger.info(f"Computing {window}-match rolling statistics...")
        df_rolling = df.copy()
        
        # Sort by player and year for proper rolling calculation
        df_rolling = df_rolling.sort_values(['name', 'year'])
        
        # Compute rolling averages for key metrics
        rolling_cols = ['runs', 'strike_rate', 'average']
        for col in rolling_cols:
            if col in df_rolling.columns:
                df_rolling[f'{col}_rolling_{window}'] = (
                    df_rolling.groupby('name')[col]
                    .rolling(window=window, min_periods=1)
                    .mean()
                    .reset_index(0, drop=True)
                )
        
        # Compute trend direction (positive/negative)
        df_rolling['form_trend'] = (
            df_rolling.groupby('name')['form_index']
            .diff()
            .fillna(0)
        )
        
        return df_rolling
    
    def detect_streaks(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Detect hot and cold streaks using z-scores
        
        Args:
            df: Input DataFrame
            
        Returns:
            DataFrame with streak indicators
        """
        self.logger.info("Detecting hot/cold streaks...")
        df_streaks = df.copy()
        
        # Calculate z-scores for form index
        df_streaks['form_zscore'] = df_streaks.groupby('name')['form_index'].transform(
            lambda x: stats.zscore(x, nan_policy='omit')
        )
        
        # Classify streaks
        df_streaks['streak_status'] = 'Average'
        df_streaks.loc[df_streaks['form_zscore'] > 1, 'streak_status'] = 'Hot'
        df_streaks.loc[df_streaks['form_zscore'] < -1, 'streak_status'] = 'Cold'
        
        # Count consecutive streaks
        df_streaks['streak_count'] = (
            df_streaks.groupby(['name', 'streak_status'])
            .cumcount() + 1
        )
        
        return df_streaks
    
    def perform_clustering(self, df: pd.DataFrame, n_clusters: int = 4) -> pd.DataFrame:
        """
        Perform K-Means clustering to identify player skill groups
        
        Args:
            df: Input DataFrame
            n_clusters: Number of clusters
            
        Returns:
            DataFrame with cluster assignments
        """
        self.logger.info(f"Performing K-Means clustering with {n_clusters} clusters...")
        df_cluster = df.copy()
        
        # Select features for clustering
        cluster_features = ['strike_rate', 'average', 'boundary_pct', 'form_index']
        
        # Ensure all features exist
        available_features = [f for f in cluster_features if f in df_cluster.columns]
        X = df_cluster[available_features].fillna(0)
        
        # Standardize features
        X_scaled = self.scaler.fit_transform(X)
        
        # Fit K-Means
        self.kmeans = KMeans(n_clusters=n_clusters, random_state=Config.RANDOM_STATE, n_init=10)
        df_cluster['cluster'] = self.kmeans.fit_predict(X_scaled)
        
        # Add cluster labels
        cluster_names = {
            0: 'Power Hitters',
            1: 'Anchors',
            2: 'Consistent Performers',
            3: 'Emerging Players'
        }
        df_cluster['cluster_name'] = df_cluster['cluster'].map(
            lambda x: cluster_names.get(x, f'Cluster {x}')
        )
        
        # Log cluster statistics
        self.logger.info("Cluster distribution:")
        for cluster_id in range(n_clusters):
            count = (df_cluster['cluster'] == cluster_id).sum()
            self.logger.info(f"  {cluster_names.get(cluster_id, f'Cluster {cluster_id}')}: {count} players")
        
        return df_cluster
    
    def analyze_and_process(self, input_file: str, output_file: str = None) -> pd.DataFrame:
        """
        Complete analysis pipeline: load, clean, compute features, analyze trends
        
        Args:
            input_file: Input CSV file path
            output_file: Optional output CSV file path
            
        Returns:
            Processed DataFrame
        """
        self.logger.info("Starting complete analysis pipeline...")
        
        # Load data
        if not self.load_data(input_file):
            return None
        
        # Clean data
        df_clean = self.clean_data()
        
        # Compute features
        df_features = self.compute_features(df_clean)
        
        # Compute rolling stats
        df_rolling = self.compute_rolling_stats(df_features, window=Config.ROLLING_WINDOW)
        
        # Detect streaks
        df_streaks = self.detect_streaks(df_rolling)
        
        # Perform clustering
        df_final = self.perform_clustering(df_streaks, n_clusters=Config.N_CLUSTERS)
        
        # Store processed data
        self.processed_df = df_final
        
        # Save if output file specified
        if output_file:
            ensure_directory(Config.DATA_PROCESSED)
            output_path = f"{Config.DATA_PROCESSED}/{output_file}"
            df_final.to_csv(output_path, index=False)
            self.logger.info(f"Saved processed data to {output_path}")
            
            # Save metadata
            metadata = self._generate_metadata(df_final)
            save_json(metadata, f"{Config.DATA_PROCESSED}/metadata.json", self.logger)
        
        self.logger.info("Analysis pipeline completed successfully")
        return df_final
    
    def _generate_metadata(self, df: pd.DataFrame) -> Dict:
        """Generate metadata about the processed dataset"""
        return {
            'total_players': len(df['name'].unique()),
            'total_records': len(df),
            'series_covered': df['series'].unique().tolist() if 'series' in df.columns else [],
            'date_range': {
                'min_year': int(df['year'].min()) if 'year' in df.columns else None,
                'max_year': int(df['year'].max()) if 'year' in df.columns else None
            },
            'features': list(df.columns),
            'clusters': int(df['cluster'].max() + 1) if 'cluster' in df.columns else 0,
            'processed_at': datetime.now().isoformat()
        }
    
    def generate_visualizations(self, output_dir: str = None) -> None:
        """
        Generate analysis visualizations
        
        Args:
            output_dir: Output directory for plots
        """
        if self.processed_df is None:
            self.logger.error("No processed data available. Run analyze_and_process() first.")
            return
        
        output_dir = output_dir or Config.OUTPUTS
        ensure_directory(output_dir)
        
        self.logger.info("Generating visualizations...")
        
        # Set style
        sns.set_style("whitegrid")
        plt.rcParams['figure.figsize'] = (12, 6)
        
        # 1. Top 10 players by form index
        self._plot_top_players(output_dir)
        
        # 2. Cluster distribution
        self._plot_clusters(output_dir)
        
        # 3. Strike rate vs Average scatter
        self._plot_scatter_analysis(output_dir)
        
        # 4. Trend analysis for top players
        self._plot_trends(output_dir)
        
        self.logger.info(f"Visualizations saved to {output_dir}")
    
    def _plot_top_players(self, output_dir: str) -> None:
        """Plot top players by form index"""
        plt.figure(figsize=(12, 6))
        top_players = self.processed_df.nlargest(10, 'form_index')
        sns.barplot(data=top_players, x='form_index', y='name', palette='viridis')
        plt.title('Top 10 Players by Form Index', fontsize=14, fontweight='bold')
        plt.xlabel('Form Index')
        plt.ylabel('Player Name')
        plt.tight_layout()
        plt.savefig(f"{output_dir}/top_players_form.png", dpi=300)
        plt.close()
    
    def _plot_clusters(self, output_dir: str) -> None:
        """Plot cluster distribution"""
        if 'cluster_name' not in self.processed_df.columns:
            return
        
        plt.figure(figsize=(10, 6))
        cluster_counts = self.processed_df['cluster_name'].value_counts()
        sns.barplot(x=cluster_counts.values, y=cluster_counts.index, palette='Set2')
        plt.title('Player Skill Clusters Distribution', fontsize=14, fontweight='bold')
        plt.xlabel('Number of Players')
        plt.ylabel('Cluster')
        plt.tight_layout()
        plt.savefig(f"{output_dir}/cluster_distribution.png", dpi=300)
        plt.close()
    
    def _plot_scatter_analysis(self, output_dir: str) -> None:
        """Plot strike rate vs average with clusters"""
        plt.figure(figsize=(12, 8))
        
        if 'cluster' in self.processed_df.columns:
            scatter = sns.scatterplot(
                data=self.processed_df, 
                x='average', 
                y='strike_rate',
                hue='cluster_name',
                size='runs',
                sizes=(50, 500),
                alpha=0.6,
                palette='Set1'
            )
        else:
            scatter = sns.scatterplot(
                data=self.processed_df,
                x='average',
                y='strike_rate',
                size='runs',
                sizes=(50, 500),
                alpha=0.6
            )
        
        plt.title('Player Performance: Strike Rate vs Average', fontsize=14, fontweight='bold')
        plt.xlabel('Batting Average')
        plt.ylabel('Strike Rate')
        plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
        plt.tight_layout()
        plt.savefig(f"{output_dir}/performance_scatter.png", dpi=300)
        plt.close()
    
    def _plot_trends(self, output_dir: str) -> None:
        """Plot trends for top players"""
        if 'form_index' not in self.processed_df.columns:
            return
        
        top_5_players = self.processed_df.nlargest(5, 'form_index')['name'].unique()
        
        plt.figure(figsize=(14, 6))
        for player in top_5_players:
            player_data = self.processed_df[self.processed_df['name'] == player].sort_values('year')
            if len(player_data) > 1:
                plt.plot(player_data['year'], player_data['form_index'], 
                        marker='o', label=player, linewidth=2)
        
        plt.title('Form Index Trends - Top 5 Players', fontsize=14, fontweight='bold')
        plt.xlabel('Year')
        plt.ylabel('Form Index')
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig(f"{output_dir}/form_trends.png", dpi=300)
        plt.close()


def main():
    """Example usage of the analyzer"""
    logger = setup_logging()
    logger.info("Starting Cricket Analyzer")
    
    analyzer = CricketAnalyzer(logger=logger)
    
    # Analyze data
    df_processed = analyzer.analyze_and_process(
        input_file=f"{Config.DATA_RAW}/all_players_raw.csv",
        output_file="player_stats.csv"
    )
    
    if df_processed is not None:
        # Generate visualizations
        analyzer.generate_visualizations()
        
        logger.info("Analysis completed successfully")
        logger.info(f"Processed {len(df_processed)} records")
    else:
        logger.error("Analysis failed")


if __name__ == "__main__":
    main()
