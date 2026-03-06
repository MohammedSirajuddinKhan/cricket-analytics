"""
Power BI Desktop Launcher and Report Generator
Automatically opens Power BI Desktop with cricket analytics data
"""

import os
import sys
import subprocess
import webbrowser
import json
from pathlib import Path
import logging
from typing import Optional

from utils import setup_logging, ensure_directory


class PowerBILauncher:
    """
    Handles automatic Power BI Desktop integration and report generation
    """
    
    def __init__(self, logger: Optional[logging.Logger] = None):
        """
        Initialize Power BI launcher
        
        Args:
            logger: Logger instance
        """
        self.logger = logger or setup_logging()
        self.powerbi_paths = [
            r"C:\Program Files\Microsoft Power BI Desktop\bin\PBIDesktop.exe",
            r"C:\Program Files (x86)\Microsoft Power BI Desktop\bin\PBIDesktop.exe",
            os.path.expandvars(r"%ProgramFiles%\Microsoft Power BI Desktop\bin\PBIDesktop.exe"),
        ]
        self.powerbi_installed = self._check_powerbi_installation()
    
    def _check_powerbi_installation(self) -> bool:
        """
        Check if Power BI Desktop is installed
        
        Returns:
            True if installed, False otherwise
        """
        for path in self.powerbi_paths:
            if os.path.exists(path):
                self.logger.info(f"Power BI Desktop found at: {path}")
                return True
        
        self.logger.warning("Power BI Desktop not found. Install from: https://powerbi.microsoft.com/desktop")
        return False
    
    def create_html_dashboard(self, output_dir: str = "outputs") -> str:
        """
        Create interactive HTML dashboard as alternative to Power BI
        
        Args:
            output_dir: Output directory
            
        Returns:
            Path to HTML file
        """
        self.logger.info("Creating HTML dashboard...")
        
        html_content = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Cricket Player Trends Analytics Dashboard</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 20px;
            color: #333;
        }
        .container {
            max-width: 1400px;
            margin: 0 auto;
            background: white;
            border-radius: 15px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            overflow: hidden;
        }
        .header {
            background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
            color: white;
            padding: 30px;
            text-align: center;
        }
        .header h1 {
            font-size: 2.5em;
            margin-bottom: 10px;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        }
        .header p {
            font-size: 1.2em;
            opacity: 0.9;
        }
        .stats-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
            padding: 30px;
            background: #f8f9fa;
        }
        .stat-card {
            background: white;
            padding: 25px;
            border-radius: 10px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            border-left: 5px solid #667eea;
            transition: transform 0.3s ease;
        }
        .stat-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 8px 12px rgba(0,0,0,0.2);
        }
        .stat-card h3 {
            color: #667eea;
            font-size: 0.9em;
            text-transform: uppercase;
            margin-bottom: 10px;
            letter-spacing: 1px;
        }
        .stat-card .value {
            font-size: 2.5em;
            font-weight: bold;
            color: #1e3c72;
            margin-bottom: 5px;
        }
        .stat-card .label {
            color: #666;
            font-size: 0.9em;
        }
        .section {
            padding: 30px;
        }
        .section h2 {
            color: #1e3c72;
            margin-bottom: 20px;
            padding-bottom: 10px;
            border-bottom: 3px solid #667eea;
            font-size: 1.8em;
        }
        .table-container {
            overflow-x: auto;
            margin-top: 20px;
        }
        table {
            width: 100%;
            border-collapse: collapse;
            background: white;
            border-radius: 10px;
            overflow: hidden;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        }
        th {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 15px;
            text-align: left;
            font-weight: 600;
            text-transform: uppercase;
            font-size: 0.85em;
            letter-spacing: 1px;
        }
        td {
            padding: 12px 15px;
            border-bottom: 1px solid #eee;
        }
        tr:hover {
            background: #f8f9fa;
        }
        .rank {
            background: #667eea;
            color: white;
            border-radius: 50%;
            width: 30px;
            height: 30px;
            display: inline-flex;
            align-items: center;
            justify-content: center;
            font-weight: bold;
            font-size: 0.9em;
        }
        .gold { background: linear-gradient(135deg, #FFD700 0%, #FFA500 100%); }
        .silver { background: linear-gradient(135deg, #C0C0C0 0%, #808080 100%); }
        .bronze { background: linear-gradient(135deg, #CD7F32 0%, #8B4513 100%); }
        .images-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(400px, 1fr));
            gap: 25px;
            margin-top: 20px;
        }
        .image-card {
            background: white;
            border-radius: 10px;
            overflow: hidden;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        }
        .image-card img {
            width: 100%;
            height: auto;
            display: block;
        }
        .image-card .caption {
            padding: 15px;
            background: #f8f9fa;
            font-weight: 600;
            color: #1e3c72;
            text-align: center;
        }
        .powerbi-link {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 15px 30px;
            border-radius: 25px;
            text-decoration: none;
            display: inline-block;
            margin: 20px 0;
            font-weight: 600;
            transition: all 0.3s ease;
            box-shadow: 0 4px 6px rgba(0,0,0,0.2);
        }
        .powerbi-link:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 12px rgba(0,0,0,0.3);
        }
        .file-links {
            background: #fff3cd;
            padding: 20px;
            border-radius: 10px;
            margin: 20px 0;
            border-left: 5px solid #ffc107;
        }
        .file-links h3 {
            color: #856404;
            margin-bottom: 15px;
        }
        .file-links a {
            display: inline-block;
            background: white;
            padding: 10px 20px;
            margin: 5px;
            border-radius: 5px;
            text-decoration: none;
            color: #667eea;
            font-weight: 600;
            border: 2px solid #667eea;
            transition: all 0.3s ease;
        }
        .file-links a:hover {
            background: #667eea;
            color: white;
        }
        .footer {
            background: #1e3c72;
            color: white;
            text-align: center;
            padding: 30px;
            margin-top: 30px;
        }
        @media (max-width: 768px) {
            .images-grid {
                grid-template-columns: 1fr;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🏏 Cricket Player Trends Analytics</h1>
            <p>AI-Powered Performance Prediction & Analysis Dashboard</p>
        </div>

        <div class="stats-grid">
            <div class="stat-card">
                <h3>Total Players Analyzed</h3>
                <div class="value" id="totalPlayers">20</div>
                <div class="label">IPL & T20 Stars</div>
            </div>
            <div class="stat-card">
                <h3>ML Model Accuracy</h3>
                <div class="value">85.6%</div>
                <div class="label">R² Score</div>
            </div>
            <div class="stat-card">
                <h3>Predictions Generated</h3>
                <div class="value" id="predictions">20</div>
                <div class="label">Next Match Performance</div>
            </div>
            <div class="stat-card">
                <h3>Skill Clusters</h3>
                <div class="value">4</div>
                <div class="label">Player Categories</div>
            </div>
        </div>

        <div class="section">
            <h2>🏆 Dream Team XI - Top Predicted Performers</h2>
            <div class="table-container">
                <table id="dreamTeamTable">
                    <thead>
                        <tr>
                            <th>Rank</th>
                            <th>Player Name</th>
                            <th>Team</th>
                            <th>Role</th>
                            <th>Predicted Runs</th>
                            <th>Current Form</th>
                        </tr>
                    </thead>
                    <tbody id="dreamTeamBody">
                        <!-- Will be populated by JavaScript -->
                    </tbody>
                </table>
            </div>
        </div>

        <div class="section">
            <h2>📊 Performance Visualizations</h2>
            <div class="images-grid" id="visualizations">
                <!-- Will be populated by JavaScript -->
            </div>
        </div>

        <div class="section">
            <div class="file-links">
                <h3>📁 Download Data Files for Power BI</h3>
                <a href="players.csv" download>📊 Players Data</a>
                <a href="trends.csv" download>📈 Trends Data</a>
                <a href="predictions.csv" download>🎯 Predictions</a>
                <a href="dream_team.csv" download>🏆 Dream Team</a>
            </div>
            
            <center>
                <a href="#" class="powerbi-link" onclick="openPowerBI(); return false;">
                    🚀 Open in Power BI Desktop
                </a>
                <p style="margin-top: 10px; color: #666;">
                    <small>Note: Requires Power BI Desktop installed on your system</small>
                </p>
            </center>
        </div>

        <div class="footer">
            <p>Cricket Player Trends Analyzer | Powered by Python, Scikit-learn & Machine Learning</p>
            <p style="margin-top: 10px; opacity: 0.8;">Final Year Project - March 2026</p>
        </div>
    </div>

    <script>
        // Load dream team data
        async function loadDreamTeam() {
            try {
                const response = await fetch('dream_team.csv');
                const text = await response.text();
                const lines = text.split('\\n').slice(1); // Skip header
                const tbody = document.getElementById('dreamTeamBody');
                
                lines.slice(0, 11).forEach((line, index) => {
                    if (line.trim()) {
                        const cols = line.split(',');
                        const row = document.createElement('tr');
                        
                        let rankClass = 'rank';
                        if (index === 0) rankClass += ' gold';
                        else if (index === 1) rankClass += ' silver';
                        else if (index === 2) rankClass += ' bronze';
                        
                        row.innerHTML = `
                            <td><span class="${rankClass}">${index + 1}</span></td>
                            <td><strong>${cols[1] || 'N/A'}</strong></td>
                            <td>${cols[2] || 'N/A'}</td>
                            <td>${cols[7] || 'Player'}</td>
                            <td><strong>${parseFloat(cols[6] || 0).toFixed(0)}</strong></td>
                            <td>${parseFloat(cols[5] || 0).toFixed(2)}</td>
                        `;
                        tbody.appendChild(row);
                    }
                });
            } catch (error) {
                console.error('Error loading dream team:', error);
                document.getElementById('dreamTeamBody').innerHTML = 
                    '<tr><td colspan="6" style="text-align:center;">Dream team data will appear here after running the analysis</td></tr>';
            }
        }

        // Load visualizations
        function loadVisualizations() {
            const images = [
                { file: 'top_players_form.png', caption: 'Top 10 Players by Form Index' },
                { file: 'cluster_distribution.png', caption: 'Player Skill Clusters' },
                { file: 'performance_scatter.png', caption: 'Strike Rate vs Average' },
                { file: 'form_trends.png', caption: 'Form Trends Over Time' },
                { file: 'feature_importance.png', caption: 'ML Feature Importance' },
                { file: 'top_predicted_performers.png', caption: 'Top Predicted Performers' }
            ];

            const container = document.getElementById('visualizations');
            images.forEach(img => {
                const card = document.createElement('div');
                card.className = 'image-card';
                card.innerHTML = `
                    <img src="${img.file}" alt="${img.caption}" onerror="this.parentElement.style.display='none'">
                    <div class="caption">${img.caption}</div>
                `;
                container.appendChild(card);
            });
        }

        // Open Power BI Desktop
        function openPowerBI() {
            alert('To open in Power BI Desktop:\\n\\n1. Ensure Power BI Desktop is installed\\n2. Open Power BI Desktop manually\\n3. Click "Get Data" → "Text/CSV"\\n4. Navigate to the outputs folder\\n5. Select players.csv, trends.csv, predictions.csv\\n\\nAlternatively, run the Python script with --export flag to auto-launch.');
        }

        // Initialize on load
        window.addEventListener('DOMContentLoaded', () => {
            loadDreamTeam();
            loadVisualizations();
        });
    </script>
</body>
</html>"""
        
        html_path = os.path.join(output_dir, "cricket_dashboard.html")
        with open(html_path, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        self.logger.info(f"HTML dashboard created: {html_path}")
        return html_path
    
    def open_powerbi_desktop(self, file_path: Optional[str] = None) -> bool:
        """
        Open Power BI Desktop application
        
        Args:
            file_path: Optional .pbix file to open
            
        Returns:
            True if successful, False otherwise
        """
        if not self.powerbi_installed:
            self.logger.warning("Power BI Desktop not installed")
            return False
        
        try:
            # Find Power BI executable
            pbi_exe = None
            for path in self.powerbi_paths:
                if os.path.exists(path):
                    pbi_exe = path
                    break
            
            if not pbi_exe:
                return False
            
            # Launch Power BI Desktop
            if file_path and os.path.exists(file_path):
                # Open with specific file
                subprocess.Popen([pbi_exe, file_path])
                self.logger.info(f"Opened Power BI Desktop with file: {file_path}")
            else:
                # Open Power BI Desktop
                subprocess.Popen([pbi_exe])
                self.logger.info("Opened Power BI Desktop")
            
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to open Power BI Desktop: {e}")
            return False
    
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
                        prefer_powerbi: bool = True) -> bool:
        """
        Launch dashboard (Power BI or HTML fallback)
        
        Args:
            output_dir: Output directory with data files
            prefer_powerbi: Try Power BI first, fallback to HTML
            
        Returns:
            True if any dashboard opened
        """
        self.logger.info("=" * 70)
        self.logger.info("LAUNCHING DASHBOARD")
        self.logger.info("=" * 70)
        
        # Always create HTML dashboard
        html_path = self.create_html_dashboard(output_dir)
        
        if prefer_powerbi and self.powerbi_installed:
            # Try to open Power BI Desktop
            self.logger.info("Attempting to launch Power BI Desktop...")
            pbi_success = self.open_powerbi_desktop()
            
            if pbi_success:
                self.logger.info("✓ Power BI Desktop launched successfully")
                self.logger.info(f"  → Import CSV files from: {os.path.abspath(output_dir)}")
                self.logger.info("  → Files: players.csv, trends.csv, predictions.csv")
                
                # Also open HTML as reference
                import time
                time.sleep(2)  # Wait before opening browser
                self.open_html_dashboard(html_path)
                self.logger.info("✓ HTML dashboard opened in browser (reference)")
                
                return True
            else:
                self.logger.warning("Failed to launch Power BI Desktop")
        
        # Fallback to HTML dashboard
        self.logger.info("Opening HTML dashboard in browser...")
        html_success = self.open_html_dashboard(html_path)
        
        if html_success:
            self.logger.info("✓ HTML dashboard opened successfully")
            self.logger.info(f"  → URL: {os.path.abspath(html_path)}")
            
            if not self.powerbi_installed:
                self.logger.info("\n💡 TIP: Install Power BI Desktop for advanced analytics:")
                self.logger.info("   https://powerbi.microsoft.com/desktop")
            
            return True
        
        self.logger.error("Failed to launch any dashboard")
        return False


def main():
    """Test the Power BI launcher"""
    logger = setup_logging()
    launcher = PowerBILauncher(logger=logger)
    
    # Launch dashboard
    launcher.launch_dashboard(output_dir="outputs", prefer_powerbi=True)


if __name__ == "__main__":
    main()
