"""
Cricket Performance Predictor
Uses machine learning to predict player performance in upcoming matches
"""

import pandas as pd
import numpy as np
import logging
import matplotlib.pyplot as plt
import seaborn as sns
from typing import Dict, List, Optional, Tuple
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import joblib
from datetime import datetime

from utils import (
    setup_logging, ensure_directory, save_json, Config
)


class PerformancePredictor:
    """
    Machine Learning model for predicting cricket player performance
    Uses RandomForestRegressor for runs/wickets prediction
    """
    
    def __init__(self, logger: Optional[logging.Logger] = None):
        """
        Initialize predictor
        
        Args:
            logger: Logger instance
        """
        self.logger = logger or setup_logging()
        self.model = None
        self.feature_names = []
        self.scaler = None
        self.train_score = None
        self.test_score = None
        
    def load_data(self, filepath: str) -> Optional[pd.DataFrame]:
        """
        Load processed cricket data
        
        Args:
            filepath: Path to processed data CSV
            
        Returns:
            DataFrame or None if failed
        """
        try:
            df = pd.read_csv(filepath)
            self.logger.info(f"Loaded {len(df)} records from {filepath}")
            return df
        except Exception as e:
            self.logger.error(f"Failed to load data: {e}")
            return None
    
    def prepare_features(self, df: pd.DataFrame) -> Tuple[pd.DataFrame, pd.Series]:
        """
        Prepare features and target for training
        
        Args:
            df: Input DataFrame with player statistics
            
        Returns:
            Tuple of (features DataFrame, target Series)
        """
        self.logger.info("Preparing features for prediction...")
        
        # Select relevant features
        feature_columns = [
            'matches', 'innings', 'balls', 'average', 'strike_rate',
            'fifties', 'hundreds', 'fours', 'sixes', 'wickets', 'economy',
            'boundary_pct', 'form_index', 'consistency', 'impact_rating'
        ]
        
        # Filter available columns
        available_features = [col for col in feature_columns if col in df.columns]
        self.feature_names = available_features
        
        # Create features
        X = df[available_features].copy()
        
        # Handle missing values
        X = X.fillna(X.median())
        
        # Target: predict next performance (runs)
        y = df['runs'].copy()
        
        self.logger.info(f"Features prepared: {len(available_features)} features, {len(X)} samples")
        
        return X, y
    
    def add_advanced_features(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Add advanced engineered features for better prediction
        
        Args:
            df: Input DataFrame
            
        Returns:
            DataFrame with additional features
        """
        df_enhanced = df.copy()
        
        # Calculate historical performance features
        df_enhanced['runs_per_match'] = df_enhanced['runs'] / df_enhanced['matches'].replace(0, 1)
        df_enhanced['balls_per_match'] = df_enhanced['balls'] / df_enhanced['matches'].replace(0, 1)
        
        # Momentum features (simulated based on form)
        df_enhanced['momentum'] = df_enhanced['form_index'] * df_enhanced['strike_rate'] / 100
        
        # Experience factor
        df_enhanced['experience_factor'] = np.log1p(df_enhanced['matches'])
        
        # Recent form (simulated as variation from average)
        df_enhanced['recent_form_deviation'] = (
            df_enhanced['strike_rate'] - df_enhanced['strike_rate'].mean()
        ) / df_enhanced['strike_rate'].std()
        
        return df_enhanced
    
    def train_model(self, X: pd.DataFrame, y: pd.Series, 
                   test_size: float = 0.2) -> Dict[str, float]:
        """
        Train RandomForest model with cross-validation
        
        Args:
            X: Features DataFrame
            y: Target Series
            test_size: Proportion of data for testing
            
        Returns:
            Dictionary of evaluation metrics
        """
        self.logger.info("Training RandomForest model...")
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=test_size, random_state=Config.RANDOM_STATE
        )
        
        # Initialize model with optimized parameters
        self.model = RandomForestRegressor(
            n_estimators=100,
            max_depth=15,
            min_samples_split=5,
            min_samples_leaf=2,
            random_state=Config.RANDOM_STATE,
            n_jobs=-1
        )
        
        # Train model
        self.model.fit(X_train, y_train)
        
        # Predictions
        y_train_pred = self.model.predict(X_train)
        y_test_pred = self.model.predict(X_test)
        
        # Calculate metrics
        metrics = {
            'train_r2': r2_score(y_train, y_train_pred),
            'test_r2': r2_score(y_test, y_test_pred),
            'train_mae': mean_absolute_error(y_train, y_train_pred),
            'test_mae': mean_absolute_error(y_test, y_test_pred),
            'train_rmse': np.sqrt(mean_squared_error(y_train, y_train_pred)),
            'test_rmse': np.sqrt(mean_squared_error(y_test, y_test_pred))
        }
        
        # Cross-validation
        cv_scores = cross_val_score(
            self.model, X, y, cv=5, scoring='r2'
        )
        metrics['cv_r2_mean'] = cv_scores.mean()
        metrics['cv_r2_std'] = cv_scores.std()
        
        # Store scores
        self.train_score = metrics['train_r2']
        self.test_score = metrics['test_r2']
        
        # Log metrics
        self.logger.info("Model training completed:")
        self.logger.info(f"  Train R²: {metrics['train_r2']:.4f}")
        self.logger.info(f"  Test R²: {metrics['test_r2']:.4f}")
        self.logger.info(f"  Test MAE: {metrics['test_mae']:.2f}")
        self.logger.info(f"  CV R² (mean±std): {metrics['cv_r2_mean']:.4f}±{metrics['cv_r2_std']:.4f}")
        
        return metrics
    
    def predict(self, X: pd.DataFrame) -> np.ndarray:
        """
        Make predictions using trained model
        
        Args:
            X: Features DataFrame
            
        Returns:
            Array of predictions
        """
        if self.model is None:
            self.logger.error("Model not trained. Call train_model() first.")
            return None
        
        predictions = self.model.predict(X)
        return predictions
    
    def predict_next_performance(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Predict next match performance for all players
        
        Args:
            df: DataFrame with player statistics
            
        Returns:
            DataFrame with predictions
        """
        self.logger.info("Predicting next performance for all players...")
        
        # Enhance features
        df_enhanced = self.add_advanced_features(df)
        
        # Prepare features
        X, _ = self.prepare_features(df_enhanced)
        
        # Make predictions
        predictions = self.predict(X)
        
        # Create results DataFrame
        results = df[['name', 'team', 'matches', 'runs', 'average', 'strike_rate', 'form_index']].copy()
        
        # Add player_type if available
        if 'player_type' in df.columns:
            results.insert(2, 'player_type', df['player_type'])
        
        results['predicted_runs_next_5'] = predictions
        
        # Calculate confidence intervals (using model's prediction variance)
        if hasattr(self.model, 'estimators_'):
            # Get predictions from all trees for confidence interval
            tree_predictions = np.array([tree.predict(X) for tree in self.model.estimators_])
            results['prediction_std'] = tree_predictions.std(axis=0)
            results['prediction_lower'] = results['predicted_runs_next_5'] - 1.96 * results['prediction_std']
            results['prediction_upper'] = results['predicted_runs_next_5'] + 1.96 * results['prediction_std']
        
        # Rank players by predicted performance
        results['predicted_rank'] = results['predicted_runs_next_5'].rank(ascending=False)
        
        # Sort by predicted runs
        results = results.sort_values('predicted_runs_next_5', ascending=False)
        
        self.logger.info(f"Generated predictions for {len(results)} players")
        
        return results
    
    def get_feature_importance(self) -> pd.DataFrame:
        """
        Get feature importance from trained model
        
        Returns:
            DataFrame with feature importance scores
        """
        if self.model is None:
            self.logger.error("Model not trained.")
            return None
        
        importance_df = pd.DataFrame({
            'feature': self.feature_names,
            'importance': self.model.feature_importances_
        })
        importance_df = importance_df.sort_values('importance', ascending=False)
        
        return importance_df
    
    def plot_feature_importance(self, output_dir: str = None) -> None:
        """
        Plot feature importance
        
        Args:
            output_dir: Output directory for plot
        """
        output_dir = output_dir or Config.OUTPUTS
        ensure_directory(output_dir)
        
        importance_df = self.get_feature_importance()
        if importance_df is None:
            return
        
        plt.figure(figsize=(10, 8))
        top_features = importance_df.head(15)
        sns.barplot(data=top_features, x='importance', y='feature', palette='viridis')
        plt.title('Top 15 Feature Importances for Performance Prediction', 
                 fontsize=14, fontweight='bold')
        plt.xlabel('Importance Score')
        plt.ylabel('Feature')
        plt.tight_layout()
        plt.savefig(f"{output_dir}/feature_importance.png", dpi=300)
        plt.close()
        
        self.logger.info(f"Feature importance plot saved to {output_dir}")
    
    def plot_prediction_analysis(self, predictions_df: pd.DataFrame, 
                                output_dir: str = None) -> None:
        """
        Create visualizations for prediction results
        
        Args:
            predictions_df: DataFrame with predictions
            output_dir: Output directory
        """
        output_dir = output_dir or Config.OUTPUTS
        ensure_directory(output_dir)
        
        # 1. Top predicted performers
        plt.figure(figsize=(12, 6))
        top_15 = predictions_df.head(15)
        sns.barplot(data=top_15, x='predicted_runs_next_5', y='name', palette='rocket')
        plt.title('Top 15 Predicted Performers (Next 5 Matches)', 
                 fontsize=14, fontweight='bold')
        plt.xlabel('Predicted Runs')
        plt.ylabel('Player')
        plt.tight_layout()
        plt.savefig(f"{output_dir}/top_predicted_performers.png", dpi=300)
        plt.close()
        
        # 2. Current vs Predicted performance
        if 'runs' in predictions_df.columns:
            plt.figure(figsize=(10, 10))
            plt.scatter(predictions_df['runs'], predictions_df['predicted_runs_next_5'], 
                       alpha=0.6, s=100)
            
            # Perfect prediction line
            max_val = max(predictions_df['runs'].max(), predictions_df['predicted_runs_next_5'].max())
            plt.plot([0, max_val], [0, max_val], 'r--', label='Perfect Prediction', linewidth=2)
            
            plt.xlabel('Current Total Runs', fontsize=12)
            plt.ylabel('Predicted Next 5 Matches Runs', fontsize=12)
            plt.title('Current Performance vs Predicted Performance', 
                     fontsize=14, fontweight='bold')
            plt.legend()
            plt.grid(True, alpha=0.3)
            plt.tight_layout()
            plt.savefig(f"{output_dir}/current_vs_predicted.png", dpi=300)
            plt.close()
        
        self.logger.info(f"Prediction analysis plots saved to {output_dir}")
    
    def generate_dream_team(self, predictions_df: pd.DataFrame, 
                           team_size: int = 11) -> pd.DataFrame:
        """
        Generate balanced predicted best XI based on predictions
        
        Creates a balanced team with:
        - 5-6 Batsmen (Aggressive + Anchor)
        - 3 All-Rounders
        - 3-4 Bowlers
        
        Args:
            predictions_df: DataFrame with predictions
            team_size: Number of players in team (default: 11)
            
        Returns:
            DataFrame with dream team
        """
        self.logger.info(f"Generating Balanced Dream Team (Top {team_size})...")
        
        df = predictions_df.copy()
        
        # Determine player_type column name
        type_col = 'player_type' if 'player_type' in df.columns else 'role'
        
        # If no type column exists, assign roles
        if type_col not in df.columns:
            df['player_type'] = df.apply(self._assign_role, axis=1)
            type_col = 'player_type'
        
        # Categorize players
        batsmen = df[df[type_col].str.contains('Batsman|Batsman', case=False, na=False)]
        bowlers = df[df[type_col].str.contains('Bowler', case=False, na=False)]
        allrounders = df[df[type_col].str.contains('All-Rounder|Rounder', case=False, na=False)]
        
        self.logger.info(f"Available: {len(batsmen)} Batsmen, {len(allrounders)} All-Rounders, {len(bowlers)} Bowlers")
        
        # Build balanced team
        dream_team = pd.DataFrame()
        
        # Select top performers from each category
        # 1. Top 5 Batsmen (by predicted runs)
        if len(batsmen) >= 5:
            dream_team = pd.concat([dream_team, batsmen.head(5)])
        else:
            dream_team = pd.concat([dream_team, batsmen])
        
        # 2. Top 3 All-Rounders (by predicted runs + wickets contribution)
        if len(allrounders) >= 3:
            dream_team = pd.concat([dream_team, allrounders.head(3)])
        else:
            dream_team = pd.concat([dream_team, allrounders])
        
        # 3. Top Bowlers to fill remaining slots
        remaining_slots = team_size - len(dream_team)
        if remaining_slots > 0 and len(bowlers) > 0:
            # For bowlers, consider wickets as well
            if 'wickets' in bowlers.columns:
                # Sort by wickets descending (bowlers are valued for wickets)
                bowlers_sorted = bowlers.sort_values('wickets', ascending=False)
            else:
                bowlers_sorted = bowlers
            dream_team = pd.concat([dream_team, bowlers_sorted.head(remaining_slots)])
        
        # If we still need more players, fill with best remaining from predictions
        remaining_slots = team_size - len(dream_team)
        if remaining_slots > 0:
            used_players = set(dream_team['name'])
            remaining = df[~df['name'].isin(used_players)].head(remaining_slots)
            dream_team = pd.concat([dream_team, remaining])
        
        # Sort by predicted performance and assign positions
        dream_team = dream_team.sort_values('predicted_runs_next_5', ascending=False)
        dream_team = dream_team.head(team_size)  # Ensure exactly team_size players
        dream_team['position'] = range(1, len(dream_team) + 1)
        
        # Add role column
        if 'role' not in dream_team.columns:
            dream_team['role'] = dream_team[type_col]
        
        # Log team composition
        self.logger.info("=" * 60)
        self.logger.info("BALANCED DREAM TEAM SELECTED:")
        self.logger.info("=" * 60)
        
        role_counts = dream_team[type_col].value_counts()
        for role, count in role_counts.items():
            self.logger.info(f"  {role}: {count} players")
        
        self.logger.info("")
        self.logger.info("Team Lineup:")
        for idx, row in dream_team.iterrows():
            role_display = row.get(type_col, 'Player')
            self.logger.info(f"  {row['position']}. {row['name']:<20} ({role_display:<20}) - "
                           f"Predicted: {row['predicted_runs_next_5']:.0f} runs")
        
        self.logger.info("=" * 60)
        
        return dream_team
    
    def _assign_role(self, row: pd.Series) -> str:
        """Assign player role based on statistics"""
        if 'wickets' in row and row['wickets'] > 20:
            return 'Bowler'
        elif 'wickets' in row and row['wickets'] > 10 and row.get('runs', 0) > 1000:
            return 'All-Rounder'
        elif row.get('strike_rate', 0) > 140:
            return 'Finisher'
        else:
            return 'Batsman'
    
    def save_model(self, filepath: str = None) -> bool:
        """
        Save trained model to disk
        
        Args:
            filepath: Path to save model
            
        Returns:
            True if successful
        """
        if self.model is None:
            self.logger.error("No model to save")
            return False
        
        filepath = filepath or f"{Config.OUTPUTS}/cricket_predictor_model.pkl"
        ensure_directory(Config.OUTPUTS)
        
        try:
            joblib.dump({
                'model': self.model,
                'feature_names': self.feature_names,
                'train_score': self.train_score,
                'test_score': self.test_score
            }, filepath)
            self.logger.info(f"Model saved to {filepath}")
            return True
        except Exception as e:
            self.logger.error(f"Failed to save model: {e}")
            return False
    
    def load_model(self, filepath: str) -> bool:
        """
        Load trained model from disk
        
        Args:
            filepath: Path to model file
            
        Returns:
            True if successful
        """
        try:
            model_data = joblib.load(filepath)
            self.model = model_data['model']
            self.feature_names = model_data['feature_names']
            self.train_score = model_data.get('train_score')
            self.test_score = model_data.get('test_score')
            self.logger.info(f"Model loaded from {filepath}")
            return True
        except Exception as e:
            self.logger.error(f"Failed to load model: {e}")
            return False


def main():
    """Example usage of the predictor"""
    logger = setup_logging()
    logger.info("Starting Cricket Performance Predictor")
    
    predictor = PerformancePredictor(logger=logger)
    
    # Load processed data
    df = predictor.load_data(f"{Config.DATA_PROCESSED}/player_stats.csv")
    
    if df is not None:
        # Enhance features
        df_enhanced = predictor.add_advanced_features(df)
        
        # Prepare features and target
        X, y = predictor.prepare_features(df_enhanced)
        
        # Train model
        metrics = predictor.train_model(X, y)
        
        # Save metrics
        save_json(metrics, f"{Config.OUTPUTS}/model_metrics.json", logger)
        
        # Plot feature importance
        predictor.plot_feature_importance()
        
        # Make predictions
        predictions_df = predictor.predict_next_performance(df_enhanced)
        
        # Save predictions
        ensure_directory(Config.OUTPUTS)
        predictions_df.to_csv(f"{Config.OUTPUTS}/predictions.csv", index=False)
        logger.info(f"Predictions saved to {Config.OUTPUTS}/predictions.csv")
        
        # Generate visualizations
        predictor.plot_prediction_analysis(predictions_df)
        
        # Generate Dream Team
        dream_team = predictor.generate_dream_team(predictions_df)
        dream_team.to_csv(f"{Config.OUTPUTS}/dream_team.csv", index=False)
        
        # Save model
        predictor.save_model()
        
        logger.info("Prediction process completed successfully")
    else:
        logger.error("Failed to load data")


if __name__ == "__main__":
    main()
