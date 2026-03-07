"""
Web Dashboard Launcher
Creates and opens modern interactive web-based analytics dashboard
"""

import os
import webbrowser
from pathlib import Path
import logging
from typing import Optional

from utils import setup_logging, ensure_directory
from modern_dashboard import ModernDashboard


class PowerBILauncher:
    """
    Handles web dashboard creation and launching
    (Legacy name kept for backward compatibility)
    """
    
    def __init__(self, logger: Optional[logging.Logger] = None):
        """
        Initialize dashboard launcher
        
        Args:
            logger: Logger instance
        """
        self.logger = logger or setup_logging()
        self.logger.info("Web Dashboard Launcher initialized")
    
    def create_html_dashboard(self, output_dir: str = "outputs") -> str:
        """
        Create modern interactive HTML dashboard with Chart.js
        
        Args:
            output_dir: Output directory
            
        Returns:
            Path to HTML file
        """
        self.logger.info("Creating modern interactive dashboard...")
        
        # Use the new modern dashboard generator
        dashboard = ModernDashboard(logger=self.logger)
        html_path = dashboard.create_dashboard(output_dir)
        
        return html_path
    
    def open_html_dashboard(self, html_path: str) -> bool:
        """
        Open HTML dashboard in default browser
        
        Args:
            html_path: Path to HTML file
            
        Returns:
            True if successful
        """
        try:
            # Convert to absolute path and use file:// URL
            abs_path = os.path.abspath(html_path)
            file_url = f"file:///{abs_path.replace(os.sep, '/')}"
            
            webbrowser.open(file_url, new=2)  # new=2 opens in new tab
            self.logger.info(f"Opened dashboard in browser: {html_path}")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to open HTML dashboard: {e}")
            return False
    
    def launch_dashboard(self, output_dir: str = "outputs", 
                        prefer_powerbi: bool = False) -> bool:
        """
        Launch web dashboard in browser
        
        Args:
            output_dir: Output directory with data files
            prefer_powerbi: Ignored (kept for backward compatibility)
            
        Returns:
            True if dashboard opened successfully
        """
        self.logger.info("=" * 70)
        self.logger.info("LAUNCHING WEB DASHBOARD")
        self.logger.info("=" * 70)
        
        # Create modern HTML dashboard
        html_path = self.create_html_dashboard(output_dir)
        
        # Open in browser
        self.logger.info("Opening interactive dashboard in browser...")
        html_success = self.open_html_dashboard(html_path)
        
        if html_success:
            self.logger.info("✓ Dashboard opened successfully in your browser!")
            self.logger.info(f"  → URL: {os.path.abspath(html_path)}")
            self.logger.info("  → Features: Live charts, predictions, dream team XI")
            return True
        
        self.logger.error("Failed to launch dashboard")
        return False


def main():
    """Test the dashboard launcher"""
    logger = setup_logging()
    launcher = PowerBILauncher(logger=logger)
    
    # Launch dashboard
    launcher.launch_dashboard(output_dir="outputs")


if __name__ == "__main__":
    main()
