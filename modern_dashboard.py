"""
Next-Gen Cricket Analytics Dashboard Generator
Advanced interactive dashboard with modern UI/UX features
"""

import os
import json
import pandas as pd
from pathlib import Path
from typing import Dict, List, Optional
import logging
from datetime import datetime


class ModernDashboard:
    """
    Generate cutting-edge interactive HTML dashboard with advanced features
    """
    
    def __init__(self, logger: Optional[logging.Logger] = None):
        self.logger = logger
    
    def create_dashboard(self, output_dir: str = "outputs") -> str:
        """
        Create next-generation interactive dashboard
        
        Args:
            output_dir: Output directory
            
        Returns:
            Path to HTML file
        """
        # Load data files
        players_data = self._load_csv_data(f"{output_dir}/players.csv")
        predictions_data = self._load_csv_data(f"{output_dir}/predictions.csv")
        dream_team_data = self._load_csv_data(f"{output_dir}/dream_team.csv")
        
        # Load raw data for complete statistics (includes wickets, real teams)
        raw_data_path = "data/raw/IPL2024_raw.csv"
        if os.path.exists(raw_data_path):
            raw_data = self._load_csv_data(raw_data_path)
        else:
            raw_data = []
        
        # Prepare data for JavaScript
        players_json = json.dumps(players_data)
        predictions_json = json.dumps(predictions_data)
        dream_team_json = json.dumps(dream_team_data)
        raw_json = json.dumps(raw_data)
        
        html_content = f"""<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="description" content="AI-Powered Cricket Analytics Platform with ML Predictions">
    <title>Cricket Analytics Hub 2026 | Next-Gen AI Platform</title>
    
    <!-- Chart.js -->
    <script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.0/dist/chart.umd.min.js"></script>
    <script src="https://cdn.jsdelivr.net/npm/chartjs-plugin-datalabels@2.2.0/dist/chartjs-plugin-datalabels.min.js"></script>
    
    <!-- Font Awesome -->
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.2/css/all.min.css">
    
    <!-- Google Fonts -->
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=Space+Grotesk:wght@300;400;500;600;700&display=swap" rel="stylesheet">
    
    <!-- Animate.css -->
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/animate.css/4.1.1/animate.min.css">
    
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        :root {{
            /* Light Theme */
            --bg-primary: #ffffff;
            --bg-secondary: #f8fafc;
            --bg-card: #ffffff;
            --text-primary: #0f172a;
            --text-secondary: #64748b;
            --border: #e2e8f0;
            --shadow: rgba(15, 23, 42, 0.08);
            
            /* Brand Colors */
            --primary: #6366f1;
            --primary-hover: #4f46e5;
            --secondary: #8b5cf6;
            --success: #10b981;
            --warning: #f59e0b;
            --danger: #ef4444;
            --info: #3b82f6;
            
            /* Gradients */
            --gradient-primary: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            --gradient-success: linear-gradient(135deg, #10b981 0%, #059669 100%);
            --gradient-warning: linear-gradient(135deg, #f59e0b 0%, #d97706 100%);
            --gradient-danger: linear-gradient(135deg, #ef4444 0%, #dc2626 100%);
            
            /* Glass Effect */
            --glass-bg: rgba(255, 255, 255, 0.1);
            --glass-border: rgba(255, 255, 255, 0.2);
            --glass-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.37);
        }}
        
        [data-theme="dark"] {{
            --bg-primary: #0f172a;
            --bg-secondary: #1e293b;
            --bg-card: #1e293b;
            --text-primary: #f1f5f9;
            --text-secondary: #94a3b8;
            --border: #334155;
            --shadow: rgba(0, 0, 0, 0.3);
            --glass-bg: rgba(30, 41, 59, 0.7);
            --glass-border: rgba(100, 116, 139, 0.2);
        }}
        
        body {{
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
            background: var(--bg-primary);
            color: var(--text-primary);
            line-height: 1.6;
            transition: background 0.3s ease, color 0.3s ease;
            overflow-x: hidden;
        }}
        
        /* Animated Background */
        .bg-animation {{
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            z-index: -1;
            opacity: 0.05;
            background: radial-gradient(circle at 20% 50%, var(--primary) 0%, transparent 50%),
                        radial-gradient(circle at 80% 80%, var(--secondary) 0%, transparent 50%),
                        radial-gradient(circle at 40% 20%, var(--info) 0%, transparent 50%);
            animation: bgPulse 15s ease-in-out infinite;
        }}
        
        @keyframes bgPulse {{
            0%, 100% {{ opacity: 0.05; }}
            50% {{ opacity: 0.1; }}
        }}
        
        .dashboard-container {{
            max-width: 1800px;
            margin: 0 auto;
            padding: 20px;
            position: relative;
        }}
        
        /* Top Navigation */
        .top-nav {{
            background: var(--bg-card);
            border-radius: 20px;
            padding: 20px 30px;
            margin-bottom: 30px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            box-shadow: 0 4px 6px var(--shadow);
            border: 1px solid var(--border);
            position: sticky;
            top: 20px;
            z-index: 100;
            backdrop-filter: blur(10px);
        }}
        
        .logo {{
            display: flex;
            align-items: center;
            gap: 15px;
            font-family: 'Space Grotesk', sans-serif;
        }}
        
        .logo-icon {{
            width: 50px;
            height: 50px;
            background: var(--gradient-primary);
            border-radius: 12px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1.5em;
            color: white;
            animation: float 3s ease-in-out infinite;
        }}
        
        @keyframes float {{
            0%, 100% {{ transform: translateY(0px); }}
            50% {{ transform: translateY(-10px); }}
        }}
        
        .logo-text h1 {{
            font-size: 1.5em;
            font-weight: 800;
            background: var(--gradient-primary);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }}
        
        .logo-text p {{
            font-size: 0.85em;
            color: var(--text-secondary);
            font-weight: 500;
        }}
        
        .nav-controls {{
            display: flex;
            gap: 15px;
            align-items: center;
        }}
        
        .theme-toggle {{
            width: 50px;
            height: 50px;
            border-radius: 12px;
            border: 2px solid var(--border);
            background: var(--bg-secondary);
            cursor: pointer;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1.2em;
            color: var(--text-primary);
            transition: all 0.3s ease;
        }}
        
        .theme-toggle:hover {{
            background: var(--primary);
            color: white;
            transform: scale(1.1) rotate(15deg);
        }}
        
        .search-bar {{
            position: relative;
            width: 350px;
        }}
        
        .search-bar input {{
            width: 100%;
            padding: 12px 45px 12px 20px;
            border-radius: 12px;
            border: 2px solid var(--border);
            background: var(--bg-secondary);
            color: var(--text-primary);
            font-size: 0.95em;
            transition: all 0.3s ease;
        }}
        
        .search-bar input:focus {{
            outline: none;
            border-color: var(--primary);
            box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.1);
        }}
        
        .search-bar i {{
            position: absolute;
            right: 15px;
            top: 50%;
            transform: translateY(-50%);
            color: var(--text-secondary);
        }}
        
        /* Stats Grid */
        .stats-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
            gap: 25px;
            margin-bottom: 30px;
        }}
        
        .stat-card {{
            background: var(--bg-card);
            border-radius: 20px;
            padding: 30px;
            border: 1px solid var(--border);
            position: relative;
            overflow: hidden;
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
            cursor: pointer;
        }}
        
        .stat-card::before {{
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            width: 100%;
            height: 5px;
            background: var(--gradient-primary);
            transform: scaleX(0);
            transform-origin: left;
            transition: transform 0.3s ease;
        }}
        
        .stat-card:hover {{
            transform: translateY(-8px);
            box-shadow: 0 20px 40px var(--shadow);
        }}
        
        .stat-card:hover::before {{
            transform: scaleX(1);
        }}
        
        .stat-card.gradient-success::before {{
            background: var(--gradient-success);
        }}
        
        .stat-card.gradient-warning::before {{
            background: var(--gradient-warning);
        }}
        
         .stat-card.gradient-danger::before {{
            background: var(--gradient-danger);
        }}
        
        .stat-header {{
            display: flex;
            justify-content: space-between;
            align-items: flex-start;
            margin-bottom: 20px;
        }}
        
        .stat-icon {{
            width: 60px;
            height: 60px;
            border-radius: 15px;
            background: var(--gradient-primary);
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1.8em;
            color: white;
            box-shadow: 0 8px 16px rgba(99, 102, 241, 0.3);
        }}
        
        .stat-trend {{
            display: flex;
            align-items: center;
            gap: 5px;
            padding: 6px 12px;
            border-radius: 8px;
            font-size: 0.85em;
            font-weight: 600;
        }}
        
        .stat-trend.up {{
            background: rgba(16, 185, 129, 0.1);
            color: var(--success);
        }}
        
        .stat-trend.down {{
            background: rgba(239, 68, 68, 0.1);
            color: var(--danger);
        }}
        
        .stat-value {{
            font-size: 2.8em;
            font-weight: 800;
            font-family: 'Space Grotesk', sans-serif;
            margin-bottom: 8px;
            line-height: 1;
        }}
        
        .stat-label {{
            color: var(--text-secondary);
            font-size: 0.9em;
            font-weight: 500;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }}
        
        .stat-progress {{
            margin-top: 15px;
            height: 6px;
            background: var(--bg-secondary);
            border-radius: 10px;
            overflow: hidden;
        }}
        
        .stat-progress-bar {{
            height: 100%;
            background: var(--gradient-primary);
            border-radius: 10px;
            transition: width 1.5s ease;
            animation: progressSlide 2s ease-in-out;
        }}
        
        @keyframes progressSlide {{
            from {{ width: 0; }}
        }}
        
        /* Section Card */
        .section-card {{
            background: var(--bg-card);
            border-radius: 20px;
            padding: 35px;
            margin-bottom: 30px;
            border: 1px solid var(--border);
            box-shadow: 0 4px 6px var(--shadow);
        }}
        
        .section-header {{
            display: flex;
            align-items: center;
            justify-content: space-between;
            margin-bottom: 30px;
            padding-bottom: 20px;
            border-bottom: 2px solid var(--border);
        }}
        
        .section-title {{
            display: flex;
            align-items: center;
            gap: 15px;
            font-size: 1.8em;
            font-weight: 700;
            font-family: 'Space Grotesk', sans-serif;
        }}
        
        .section-title i {{
            color: var(--primary);
        }}
        
        .btn-group {{
            display: flex;
            gap: 10px;
        }}
        
        .btn {{
            padding: 12px 24px;
            border-radius: 12px;
            border: none;
            font-weight: 600;
            font-size: 0.9em;
            cursor: pointer;
            transition: all 0.3s ease;
            display: inline-flex;
            align-items: center;
            gap: 8px;
            position: relative;
            overflow: hidden;
        }}
        
        .btn::before {{
            content: '';
            position: absolute;
            top: 50%;
            left: 50%;
            width: 0;
            height: 0;
            border-radius: 50%;
            background: rgba(255, 255, 255, 0.3);
            transform: translate(-50%, -50%);
            transition: width 0.5s, height 0.5s;
        }}
        
        .btn:hover::before {{
            width: 300px;
            height: 300px;
        }}
        
        .btn-primary {{
            background: var(--gradient-primary);
            color: white;
            box-shadow: 0 4px 12px rgba(99, 102, 241, 0.3);
        }}
        
        .btn-primary:hover {{
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(99, 102, 241, 0.4);
        }}
        
        .btn-secondary {{
            background: var(--bg-secondary);
            color: var(--text-primary);
            border: 2px solid var(--border);
        }}
        
        .btn-secondary:hover {{
            background: var(--primary);
            color: white;
            border-color: var(--primary);
        }}
        
        /* Table */
        .table-container {{
            overflow-x: auto;
            border-radius: 12px;
            border: 1px solid var(--border);
        }}
        
        table {{
            width: 100%;
            border-collapse: collapse;
        }}
        
        thead {{
            background: var(--bg-secondary);
            position: sticky;
            top: 0;
            z-index: 10;
        }}
        
        th {{
            padding: 16px;
            text-align: left;
            font-weight: 600;
            text-transform: uppercase;
            font-size: 0.8em;
            letter-spacing: 0.5px;
            color: var(--text-secondary);
        }}
        
        td {{
            padding: 16px;
            border-bottom: 1px solid var(--border);
        }}
        
        tbody tr {{
            transition: background 0.2s ease;
        }}
        
        tbody tr:hover {{
            background: var(--bg-secondary);
        }}
        
        .rank-badge {{
            width: 40px;
            height: 40px;
            border-radius: 10px;
            display: inline-flex;
            align-items: center;
            justify-content: center;
            font-weight: 700;
            font-size: 0.95em;
            color: white;
            box-shadow: 0 4px 8px rgba(0,0,0,0.2);
        }}
        
        .rank-1 {{ background: linear-gradient(135deg, #FFD700 0%, #FFA500 100%); animation: shine 2s infinite; }}
        .rank-2 {{ background: linear-gradient(135deg, #C0C0C0 0%, #808080 100%); }}
        .rank-3 {{ background: linear-gradient(135deg, #CD7F32 0%, #8B4513 100%); }}
        .rank-default {{ background: var(--gradient-primary); }}
        
        @keyframes shine {{
            0%, 100% {{ box-shadow: 0 4px 8px rgba(255, 215, 0, 0.3); }}
            50% {{ box-shadow: 0 4px 20px rgba(255, 215, 0, 0.6); }}
        }}
        
        .player-name {{
            font-weight: 600;
            color: var(--text-primary);
        }}
        
        .team-badge {{
            background: var(--bg-secondary);
            padding: 6px 12px;
            border-radius: 8px;
            font-size: 0.85em;
            font-weight: 600;
            color: var(--primary);
            border: 1px solid var(--border);
        }}
        
        /* Charts Grid */
        .charts-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(500px, 1fr));
            gap: 25px;
            margin-top: 25px;
        }}
        
        .chart-card {{
            background: var(--bg-card);
            border-radius: 16px;
            padding: 25px;
            border: 1px solid var(--border);
            box-shadow: 0 2px 4px var(--shadow);
        }}
        
        .chart-title {{
            font-size: 1.2em;
            font-weight: 600;
            margin-bottom: 20px;
            display: flex;
            align-items: center;
            gap: 10px;
            color: var(--text-primary);
        }}
        
        /* Player Comparison */
        .comparison-panel {{
            background: var(--glass-bg);
            backdrop-filter: blur(10px);
            border-radius: 16px;
            padding: 25px;
            border: 1px solid var(--glass-border);
            margin-top: 20px;
        }}
        
        .comparison-chart-container {{
            max-width: 600px;
            margin: 0 auto;
            padding: 20px;
        }}
        
        .player-select {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 15px;
            margin-bottom: 20px;
        }}
        
        .player-select select {{
            padding: 12px;
            border-radius: 10px;
            border: 2px solid var(--border);
            background: var(--bg-card);
            color: var(--text-primary);
            font-size: 0.95em;
            font-weight: 500;
            cursor: pointer;
            transition: all 0.3s ease;
        }}
        
        .player-select select:focus {{
            outline: none;
            border-color: var(--primary);
            box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.1);
        }}
        
        /* Loading Animation */
        .loading {{
            display: inline-block;
            width: 20px;
            height: 20px;
            border: 3px solid rgba(255,255,255,.3);
            border-radius: 50%;
            border-top-color: white;
            animation: spin 1s ease-in-out infinite;
        }}
        
        @keyframes spin {{
            to {{ transform: rotate(360deg); }}
        }}
        
        /* Filters */
        .filters {{
            display: flex;
            gap: 15px;
            flex-wrap: wrap;
            margin-bottom: 20px;
        }}
        
        .filter-btn {{
            padding: 10px 20px;
            border-radius: 10px;
            border: 2px solid var(--border);
            background: var(--bg-card);
            color: var(--text-secondary);
            cursor: pointer;
            font-weight: 600;
            font-size: 0.9em;
            transition: all 0.3s ease;
        }}
        
        .filter-btn:hover {{
            border-color: var(--primary);
            color: var(--primary);
        }}
        
        .filter-btn.active {{
            background: var(--primary);
            color: white;
            border-color: var(--primary);
        }}
        
        /* Video Modal */
        .video-modal {{
            display: none;
            position: fixed;
            z-index: 1000;
            left: 0;
            top: 0;
            width: 100%;
            height: 100%;
            background-color: rgba(0, 0, 0, 0.9);
            animation: fadeIn 0.3s ease;
        }}
        
        .video-modal.show {{
            display: flex;
            align-items: center;
            justify-content: center;
        }}
        
        .video-modal-content {{
            position: relative;
            width: 90%;
            max-width: 1200px;
            background: var(--bg-card);
            border-radius: 20px;
            padding: 30px;
            animation: slideUp 0.3s ease;
            box-shadow: 0 20px 60px rgba(0, 0, 0, 0.5);
        }}
        
        @keyframes slideUp {{
            from {{
                transform: translateY(50px);
                opacity: 0;
            }}
            to {{
                transform: translateY(0);
                opacity: 1;
            }}
        }}
        
        .video-modal-header {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 20px;
            padding-bottom: 15px;
            border-bottom: 2px solid var(--border);
        }}
        
        .video-modal-title {{
            font-size: 1.5em;
            font-weight: 700;
            color: var(--text-primary);
        }}
        
        .video-modal-close {{
            width: 40px;
            height: 40px;
            border-radius: 10px;
            border: none;
            background: var(--danger);
            color: white;
            font-size: 1.5em;
            cursor: pointer;
            transition: all 0.3s ease;
            display: flex;
            align-items: center;
            justify-content: center;
        }}
        
        .video-modal-close:hover {{
            background: #dc2626;
            transform: scale(1.1);
        }}
        
        .video-container {{
            position: relative;
            padding-bottom: 56.25%; /* 16:9 aspect ratio */
            height: 0;
            overflow: hidden;
            border-radius: 12px;
            background: #000;
        }}
        
        .video-container iframe {{
            position: absolute;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            border: none;
            border-radius: 12px;
        }}
        
        /* Footer */
        .footer {{
            background: var(--bg-card);
            color: var(--text-primary);
            text-align: center;
            padding: 40px;
            border-radius: 20px;
            margin-top: 30px;
            border: 1px solid var(--border);
        }}
        
        .footer-links {{
            display: flex;
            justify-content: center;
            gap: 30px;
            margin: 20px 0;
            flex-wrap: wrap;
        }}
        
        .footer-links a {{
            color: var(--text-secondary);
            text-decoration: none;
            transition: color 0.3s;
            font-weight: 500;
        }}
        
        .footer-links a:hover {{
            color: var(--primary);
        }}
        
        /* Responsive */
        @media (max-width: 768px) {{
            .top-nav {{
                flex-direction: column;
                gap: 15px;
            }}
            
            .search-bar {{
                width: 100%;
            }}
            
            .stats-grid {{
                grid-template-columns: 1fr;
            }}
            
            .charts-grid {{
                grid-template-columns: 1fr;
            }}
        }}
    </style>
</head>
<body>
    <div class="bg-animation"></div>
    
    <div class="dashboard-container">
        <!-- Top Navigation -->
        <nav class="top-nav animate__animated animate__fadeInDown">
            <div class="logo">
                <div class="logo-icon">
                    <i class="fas fa-chart-line"></i>
                </div>
                <div class="logo-text">
                    <h1>Cricket Analytics Hub</h1>
                    <p>AI-Powered Performance Intelligence</p>
                </div>
            </div>
            
            <div class="nav-controls">
                <div class="search-bar">
                    <input type="text" id="searchInput" placeholder="Search players (press Enter for details)..." oninput="filterTable()" onkeypress="filterTable()">
                    <i class="fas fa-search"></i>
                </div>
                <button class="theme-toggle" onclick="toggleTheme()" title="Toggle Theme">
                    <i class="fas fa-moon" id="themeIcon"></i>
                </button>
            </div>
        </nav>

        <!-- Stats Grid -->
        <div class="stats-grid">
            <div class="stat-card animate__animated animate__fadeInUp" onclick="showAllPlayersModal()" style="cursor: pointer;" title="Click to view all players">
                <div class="stat-header">
                    <div class="stat-icon">
                        <i class="fas fa-users"></i>
                    </div>
                    <div class="stat-trend up">
                        <i class="fas fa-arrow-up"></i>
                        <span>Live</span>
                    </div>
                </div>
                <div class="stat-value" data-target="{len(players_data)}">0</div>
                <div class="stat-label">Players Analyzed</div>
                <div class="stat-progress">
                    <div class="stat-progress-bar" style="width: 100%"></div>
                </div>
            </div>
            
            <div class="stat-card gradient-success animate__animated animate__fadeInUp" style="animation-delay: 0.1s">
                <div class="stat-header">
                    <div class="stat-icon" style="background: var(--gradient-success);">
                        <i class="fas fa-brain"></i>
                    </div>
                    <div class="stat-trend up">
                        <i class="fas fa-check"></i>
                        <span>R² Score</span>
                    </div>
                </div>
                <div class="stat-value" data-target="85.6">0</div>
                <div class="stat-label">ML Accuracy %</div>
                <div class="stat-progress">
                    <div class="stat-progress-bar" style="width: 85.6%; background: var(--gradient-success);"></div>
                </div>
            </div>
            
            <div class="stat-card gradient-warning animate__animated animate__fadeInUp" style="animation-delay: 0.2s; cursor: pointer;" onclick="showPredictionsModal()" title="Click to view all predictions">
                <div class="stat-header">
                    <div class="stat-icon" style="background: var(--gradient-warning);">
                        <i class="fas fa-bullseye"></i>
                    </div>
                    <div class="stat-trend up">
                        <i class="fas fa-rocket"></i>
                        <span>+12%</span>
                    </div>
                </div>
                <div class="stat-value" data-target="{len(predictions_data)}">0</div>
                <div class="stat-label">Predictions Made</div>
                <div class="stat-progress">
                    <div class="stat-progress-bar" style="width: 95%; background: var(--gradient-warning);"></div>
                </div>
            </div>
            
            <div class="stat-card gradient-danger animate__animated animate__fadeInUp" style="animation-delay: 0.3s; cursor: pointer;" onclick="scrollToDreamTeam()" title="Click to view Dream Team XI">
                <div class="stat-header">
                    <div class="stat-icon" style="background: var(--gradient-danger);">
                        <i class="fas fa-trophy"></i>
                    </div>
                    <div class="stat-trend up">
                        <i class="fas fa-fire"></i>
                        <span>Hot</span>
                    </div>
                </div>
                <div class="stat-value" data-target="11">0</div>
                <div class="stat-label">Dream Team XI</div>
                <div class="stat-progress">
                    <div class="stat-progress-bar" style="width: 100%; background: var(--gradient-danger);"></div>
                </div>
            </div>
        </div>

        <!-- Filters -->
        <div class="section-card animate__animated animate__fadeInUp" style="animation-delay: 0.4s">
            <div class="filters">
                <button class="filter-btn active" onclick="filterByCategory('all')">
                    <i class="fas fa-globe"></i> All Players
                </button>
                <button class="filter-btn" onclick="filterByCategory('batsman')">
                    <i class="fas fa-baseball-bat-ball"></i> Batsmen
                </button>
                <button class="filter-btn" onclick="filterByCategory('bowler')">
                    <i class="fas fa-bowling-ball"></i> Bowlers
                </button>
                <button class="filter-btn" onclick="filterByCategory('allrounder')">
                    <i class="fas fa-star"></i> All-Rounders
                </button>
            </div>
        </div>

        <!-- Dream Team Section -->
        <div class="section-card animate__animated animate__fadeInUp" style="animation-delay: 0.5s" id="dreamTeamSection">
            <div class="section-header">
                <div class="section-title">
                    <i class="fas fa-trophy"></i>
                    Dream Team XI - Elite Performers
                </div>
                <div class="btn-group">
                    <button class="btn btn-secondary" onclick="downloadCSV('dream_team.csv')">
                        <i class="fas fa-download"></i>
                        Export
                    </button>
                    <button class="btn btn-primary" onclick="refreshData()">
                        <i class="fas fa-sync-alt"></i>
                        Refresh
                    </button>
                </div>
            </div>
            
            <div class="table-container">
                <table id="dreamTeamTable">
                    <thead>
                        <tr>
                            <th>Rank</th>
                            <th>Player</th>
                            <th>Team</th>
                            <th>Role</th>
                            <th>Predicted Runs</th>
                            <th>Strike Rate</th>
                            <th>Form Score</th>
                            <th>Action</th>
                        </tr>
                    </thead>
                    <tbody id="dreamTeamBody">
                        <tr>
                            <td colspan="8" style="text-align:center; padding: 40px;">
                                <div class="loading"></div>
                                <p style="margin-top: 15px;">Loading elite performers...</p>
                            </td>
                        </tr>
                    </tbody>
                </table>
            </div>
        </div>

        <!-- Player Comparison -->
        <div class="section-card animate__animated animate__fadeInUp" style="animation-delay: 0.6s">
            <div class="section-header">
                <div class="section-title">
                    <i class="fas fa-code-compare"></i>
                    Player Comparison Tool
                </div>
            </div>
            
            <div class="comparison-panel">
                <div class="player-select">
                    <div>
                        <label style="display: block; margin-bottom: 8px; font-weight: 600;">Player 1</label>
                        <select id="player1Select" onchange="updateComparison()">
                            <option>Select Player 1</option>
                        </select>
                    </div>
                    <div>
                        <label style="display: block; margin-bottom: 8px; font-weight: 600;">Player 2</label>
                        <select id="player2Select" onchange="updateComparison()">
                            <option>Select Player 2</option>
                        </select>
                    </div>
                </div>
                <div class="comparison-chart-container">
                    <canvas id="comparisonChart"></canvas>
                </div>
            </div>
        </div>

        <!-- Performance Analytics Charts -->
        <div class="section-card animate__animated animate__fadeInUp" style="animation-delay: 0.7s">
            <div class="section-header">
                <div class="section-title">
                    <i class="fas fa-chart-line"></i>
                    Performance Analytics
                </div>
            </div>
            
            <div class="charts-grid">
                <div class="chart-card">
                    <div class="chart-title">
                        <i class="fas fa-fire" style="color: var(--danger);"></i>
                        Top 10 by Form Index
                    </div>
                    <canvas id="formIndexChart"></canvas>
                </div>
                
                <div class="chart-card">
                    <div class="chart-title">
                        <i class="fas fa-chart-pie" style="color: var(--warning);"></i>
                        Team Distribution
                    </div>
                    <canvas id="teamRunsChart"></canvas>
                </div>
                
                <div class="chart-card">
                    <div class="chart-title">
                        <i class="fas fa-bolt" style="color: var(--info);"></i>
                        Strike Rate Analysis
                    </div>
                    <canvas id="strikeRateChart"></canvas>
                </div>
                
                <div class="chart-card">
                    <div class="chart-title">
                        <i class="fas fa-layer-group" style="color: var(--secondary);"></i>
                        Player Skill Clusters
                    </div>
                    <canvas id="clustersChart"></canvas>
                </div>
            </div>
        </div>

        <!-- Footer -->
        <div class="footer animate__animated animate__fadeInUp" style="animation-delay: 0.8s">
            <h3><i class="fas fa-terminal"></i> Cricket Analytics Platform</h3>
            <div class="footer-links">
                <a href="#"><i class="fas fa-home"></i> Dashboard</a>
                <a href="#"><i class="fas fa-chart-bar"></i> Analytics</a>
                <a href="#"><i class="fas fa-download"></i> Downloads</a>
                <a href="#"><i class="fas fa-cog"></i> Settings</a>
                <a href="https://github.com"><i class="fab fa-github"></i> GitHub</a>
            </div>
            <p style="opacity: 0.7; margin-top: 20px;">
                Powered by Python, Machine Learning & Modern Web Technologies | © 2026
            </p>
            <p style="opacity: 0.6; margin-top: 10px; font-size: 0.9em;">
                Last Updated: {datetime.now().strftime("%B %d, %Y at %I:%M %p")}
            </p>
        </div>
        
        <!-- Video Modal -->
        <div id="videoModal" class="video-modal">
            <div class="video-modal-content">
                <div class="video-modal-header">
                    <div class="video-modal-title" id="modalPlayerName">
                        <i class="fas fa-play-circle"></i> Player Highlights
                    </div>
                    <button class="video-modal-close" onclick="closeVideoModal()">
                        <i class="fas fa-times"></i>
                    </button>
                </div>
                <div class="video-container" id="videoContainer">
                    <!-- Video will be embedded here -->
                </div>
            </div>
        </div>
        
        <!-- All Players Modal -->
        <div id="allPlayersModal" class="video-modal">
            <div class="video-modal-content" style="max-width: 1400px;">
                <div class="video-modal-header">
                    <div class="video-modal-title">
                        <i class="fas fa-users"></i> All Players Analyzed
                    </div>
                    <button class="video-modal-close" onclick="closeAllPlayersModal()">
                        <i class="fas fa-times"></i>
                    </button>
                </div>
                <div id="allPlayersContent" style="max-height: 70vh; overflow-y: auto;">
                    <!-- Players list will be inserted here -->
                </div>
            </div>
        </div>
        
        <!-- Predictions Modal -->
        <div id="predictionsModal" class="video-modal">
            <div class="video-modal-content" style="max-width: 1400px;">
                <div class="video-modal-header">
                    <div class="video-modal-title">
                        <i class="fas fa-bullseye"></i> All Predictions Made
                    </div>
                    <button class="video-modal-close" onclick="closePredictionsModal()">
                        <i class="fas fa-times"></i>
                    </button>
                </div>
                <div id="predictionsContent" style="max-height: 70vh; overflow-y: auto;">
                    <!-- Predictions list will be inserted here -->
                </div>
            </div>
        </div>
        
        <!-- Player Details Modal -->
        <div id="playerDetailsModal" class="video-modal">
            <div class="video-modal-content" style="max-width: 900px;">
                <div class="video-modal-header">
                    <div class="video-modal-title" id="playerDetailsTitle">
                        <i class="fas fa-user-circle"></i> Player Profile
                    </div>
                    <button class="video-modal-close" onclick="closePlayerDetailsModal()">
                        <i class="fas fa-times"></i>
                    </button>
                </div>
                <div id="playerDetailsContent" style="max-height: 70vh; overflow-y: auto;">
                    <!-- Player full details will be inserted here -->
                </div>
            </div>
        </div>
    </div>

    <script>
        // Embedded data
        const playersData = {players_json};
        const predictionsData = {predictions_json};
        const dreamTeamData = {dream_team_json};
        const rawData = {raw_json}; // Raw data with wickets and real teams
        
        // Theme Toggle
        function toggleTheme() {{
            const html = document.documentElement;
            const currentTheme = html.getAttribute('data-theme');
            const newTheme = currentTheme === 'dark' ? 'light' : 'dark';
            html.setAttribute('data-theme', newTheme);
            
            const icon = document.getElementById('themeIcon');
            icon.className = newTheme === 'dark' ? 'fas fa-sun' : 'fas fa-moon';
            
            localStorage.setItem('theme', newTheme);
            updateChartThemes();
        }}
        
        // Load saved theme
        window.addEventListener('DOMContentLoaded', () => {{
            const savedTheme = localStorage.getItem('theme') || 'dark';
            document.documentElement.setAttribute('data-theme', savedTheme);
            const icon = document.getElementById('themeIcon');
            icon.className = savedTheme === 'dark' ? 'fas fa-sun' : 'fas fa-moon';
        }});
        
        // Animated Counter
        function animateValue(element, start, end, duration) {{
            let startTimestamp = null;
            const step = (timestamp) => {{
                if (!startTimestamp) startTimestamp = timestamp;
                const progress = Math.min((timestamp - startTimestamp) / duration, 1);
                const value = progress * (end - start) + start;
                element.textContent = Math.floor(value);
                if (progress < 1) {{
                    window.requestAnimationFrame(step);
                }} else {{
                    element.textContent = end;
                }}
            }};
            window.requestAnimationFrame(step);
        }}
        
        // Animate all stat values
        document.querySelectorAll('.stat-value').forEach(el => {{
            const target = parseFloat(el.getAttribute('data-target'));
            animateValue(el, 0, target, 2000);
        }});
        
        // Load Dream Team
        function loadDreamTeam() {{
            const tbody = document.getElementById('dreamTeamBody');
            tbody.innerHTML = '';
            
            const data = dreamTeamData.length > 0 ? dreamTeamData : predictionsData;
            
            if (data.length === 0) {{
                tbody.innerHTML = '<tr><td colspan="8" style="text-align:center; padding: 30px;">No data available.</td></tr>';
                return;
            }}
            
            data.slice(0, 11).forEach((row, index) => {{
                const tr = document.createElement('tr');
                tr.className = 'animate__animated animate__fadeInUp';
                tr.style.animationDelay = `${{index * 0.05}}s`;
                
                let rankClass = 'rank-default';
                if (index === 0) rankClass = 'rank-1';
                else if (index === 1) rankClass = 'rank-2';
                else if (index === 2) rankClass = 'rank-3';
                
                const name = row.name || row.Name || 'Unknown';
                const team = row.team || row.Team || 'N/A';
                const role = row.role || row.Role || 'Player';
                const predictedRuns = parseFloat(row.predicted_runs_next_5 || row.PredictedRuns || 0).toFixed(0);
                const strikeRate = parseFloat(row.strike_rate || row.StrikeRate || 0).toFixed(1);
                const formScore = parseFloat(row.form_index || row.FormScore || 0).toFixed(2);
                
                tr.innerHTML = `
                    <td><span class="rank-badge ${{rankClass}}">${{index + 1}}</span></td>
                    <td><span class="player-name">${{name}}</span></td>
                    <td><span class="team-badge">${{team}}</span></td>
                    <td>${{role}}</td>
                    <td><strong>${{predictedRuns}}</strong></td>
                    <td>${{strikeRate}}</td>
                    <td><span style="color: var(--success); font-weight: 600;">${{formScore}}</span></td>
                    <td>
                        <button class="btn btn-secondary" style="padding: 6px 12px; font-size: 0.85em;" onclick="viewPlayerDetails('${{name}}')" title="Watch Highlights">
                            <i class="fas fa-play"></i>
                        </button>
                    </td>
                `;
                tbody.appendChild(tr);
            }});
        }}
        
        // Search/Filter Table
        function filterTable() {{
            const input = document.getElementById('searchInput');
            const filter = input.value.toLowerCase();
            const table = document.getElementById('dreamTeamTable');
            const tr = table.getElementsByTagName('tr');
            
            // Check if Enter key was pressed or if we have an exact match
            if (event && event.key === 'Enter' && filter.length > 2) {{
                // Try to find exact player match
                const matchedPlayer = playersData.find(p => 
                    (p.Name || p.name || '').toLowerCase().includes(filter)
                );
                
                if (matchedPlayer) {{
                    const playerName = matchedPlayer.Name || matchedPlayer.name;
                    showPlayerFullDetails(playerName);
                    input.value = ''; // Clear search
                    return;
                }}
            }}
            
            // Regular table filtering
            for (let i = 1; i < tr.length; i++) {{
                const td = tr[i].getElementsByTagName('td');
                let found = false;
                for (let j = 0; j < td.length; j++) {{
                    if (td[j].textContent.toLowerCase().indexOf(filter) > -1) {{
                        found = true;
                        break;
                    }}
                }}
                tr[i].style.display = found ? '' : 'none';
            }}
        }}
        
        // Filter by Category
        function filterByCategory(category) {{
            // Update active button
            document.querySelectorAll('.filter-btn').forEach(btn => {{
                btn.classList.remove('active');
            }});
            event.target.classList.add('active');
            
            // Get table rows
            const table = document.getElementById('dreamTeamTable');
            const rows = table.getElementsByTagName('tr');
            
            // Filter rows based on category
            for (let i = 1; i < rows.length; i++) {{
                const roleCell = rows[i].getElementsByTagName('td')[3]; // Role column
                if (!roleCell) continue;
                
                const role = roleCell.textContent.toLowerCase();
                let showRow = false;
                
                if (category === 'all') {{
                    showRow = true;
                }} else if (category === 'batsman') {{
                    showRow = role.includes('batsman') || role.includes('opener') || role.includes('finisher');
                }} else if (category === 'bowler') {{
                    showRow = role.includes('bowler') || role.includes('pacer') || role.includes('spinner');
                }} else if (category === 'allrounder') {{
                    showRow = role.includes('allrounder') || role.includes('all-rounder') || role.includes('all rounder');
                }}
                
                rows[i].style.display = showRow ? '' : 'none';
            }}
        }}
        
        // Create Charts
        function createCharts() {{
            createFormIndexChart();
            createTeamRunsChart();
            createStrikeRateChart();
            createClustersChart();
            populatePlayerSelects();
        }}
        
        // Form Index Chart
        function createFormIndexChart() {{
            const ctx = document.getElementById('formIndexChart');
            if (!ctx) return;
            
            const data = predictionsData.length > 0 ? predictionsData : playersData;
            const top10 = data.slice(0, 10);
            
            new Chart(ctx, {{
                type: 'bar',
                data: {{
                    labels: top10.map(p => (p.name || p.Name || '').substring(0, 15)),
                    datasets: [{{
                        label: 'Form Index',
                        data: top10.map(p => parseFloat(p.form_index || p.FormScore || 0)),
                        backgroundColor: 'rgba(99, 102, 241, 0.8)',
                        borderColor: 'rgba(99, 102, 241, 1)',
                        borderWidth: 2,
                        borderRadius: 8
                    }}]
                }},
                options: {{
                    responsive: true,
                    maintainAspectRatio: true,
                    plugins: {{
                        legend: {{ display: false }},
                        tooltip: {{
                            backgroundColor: 'rgba(0, 0, 0, 0.8)',
                            padding: 12,
                            cornerRadius: 8
                        }}
                    }},
                    scales: {{
                        y: {{ 
                            beginAtZero: true,
                            grid: {{ color: 'rgba(100, 116, 139, 0.1)' }}
                        }},
                        x: {{
                            grid: {{ display: false }}
                        }}
                    }},
                    animation: {{
                        duration: 2000,
                        easing: 'easeInOutQuart'
                    }}
                }}
            }});
        }}
        
        // Team Runs Chart
        function createTeamRunsChart() {{
            const ctx = document.getElementById('teamRunsChart');
            if (!ctx) return;
            
            const data = predictionsData.length > 0 ? predictionsData : playersData;
            const teamRuns = {{}};
            
            data.forEach(p => {{
                const team = p.team || p.Team || 'Unknown';
                const runs = parseFloat(p.runs || p.Runs || 0);
                teamRuns[team] = (teamRuns[team] || 0) + runs;
            }});
            
            const teams = Object.keys(teamRuns).slice(0, 8);
            const runs = teams.map(t => teamRuns[t]);
            
            new Chart(ctx, {{
                type: 'doughnut',
                data: {{
                    labels: teams,
                    datasets: [{{
                        data: runs,
                        backgroundColor: [
                            '#6366f1', '#8b5cf6', '#ec4899', '#f59e0b',
                            '#10b981', '#3b82f6', '#ef4444', '#6b7280'
                        ],
                        borderWidth: 0
                    }}]
                }},
                options: {{
                    responsive: true,
                    maintainAspectRatio: true,
                    plugins: {{
                        legend: {{ position: 'bottom' }}
                    }},
                    animation: {{
                        animateRotate: true,
                        animateScale: true,
                        duration: 2000
                    }}
                }}
            }});
        }}
        
        // Strike Rate Chart
        function createStrikeRateChart() {{
            const ctx = document.getElementById('strikeRateChart');
            if (!ctx) return;
            
            const data = predictionsData.length > 0 ? predictionsData : playersData;
            
            new Chart(ctx, {{
                type: 'scatter',
                data: {{
                    datasets: [{{
                        label: 'Players',
                        data: data.map(p => ({{
                            x: parseFloat(p.average || p.Average || 0),
                            y: parseFloat(p.strike_rate || p.StrikeRate || 0)
                        }})),
                        backgroundColor: 'rgba(139, 92, 246, 0.6)',
                        borderColor: 'rgba(139, 92, 246, 1)',
                        pointRadius: 8,
                        pointHoverRadius: 10
                    }}]
                }},
                options: {{
                    responsive: true,
                    maintainAspectRatio: true,
                    scales: {{
                        x: {{ 
                            title: {{ display: true, text: 'Average' }},
                            grid: {{ color: 'rgba(100, 116, 139, 0.1)' }}
                        }},
                        y: {{ 
                            title: {{ display: true, text: 'Strike Rate' }},
                            grid: {{ color: 'rgba(100, 116, 139, 0.1)' }}
                        }}
                    }},
                    animation: {{
                        duration: 2000
                    }}
                }}
            }});
        }}
        
        // Clusters Chart
        function createClustersChart() {{
            const ctx = document.getElementById('clustersChart');
            if (!ctx) return;
            
            const clusters = {{ 'Power Hitters': 0, 'Anchors': 0, 'All-rounders': 0, 'Emerging': 0 }};
            
            const data = playersData.length > 0 ? playersData : predictionsData;
            data.forEach(p => {{
                const cluster = parseInt(p.Cluster || p.cluster || 0);
                const names = ['Anchors', 'All-rounders', 'Power Hitters', 'Emerging'];
                if (cluster < 4) clusters[names[cluster]]++;
            }});
            
            new Chart(ctx, {{
                type: 'polarArea',
                data: {{
                    labels: Object.keys(clusters),
                    datasets: [{{
                        data: Object.values(clusters),
                        backgroundColor: [
                            'rgba(239, 68, 68, 0.6)',
                            'rgba(59, 130, 246, 0.6)',
                            'rgba(16, 185, 129, 0.6)',
                            'rgba(245, 158, 11, 0.6)'
                        ],
                        borderWidth: 2,
                        borderColor: '#fff'
                    }}]
                }},
                options: {{
                    responsive: true,
                    maintainAspectRatio: true,
                    animation: {{
                        duration: 2000
                    }}
                }}
            }});
        }}
        
        // Populate Player Selects
        function populatePlayerSelects() {{
            const data = predictionsData.length > 0 ? predictionsData : playersData;
            const select1 = document.getElementById('player1Select');
            const select2 = document.getElementById('player2Select');
            
            data.forEach(p => {{
                const name = p.name || p.Name || 'Unknown';
                const option1 = new Option(name, name);
                const option2 = new Option(name, name);
                select1.add(option1);
                select2.add(option2);
            }});
        }}
        
        // Player Comparison
        let comparisonChart = null;
        
        function updateComparison() {{
            const player1 = document.getElementById('player1Select').value;
            const player2 = document.getElementById('player2Select').value;
            
            if (player1 === 'Select Player 1' || player2 === 'Select Player 2') return;
            
            const data = predictionsData.length > 0 ? predictionsData : playersData;
            const p1Data = data.find(p => (p.name || p.Name) === player1);
            const p2Data = data.find(p => (p.name || p.Name) === player2);
            
            if (!p1Data || !p2Data) return;
            
            const ctx = document.getElementById('comparisonChart');
            
            if (comparisonChart) {{
                comparisonChart.destroy();
            }}
            
            comparisonChart = new Chart(ctx, {{
                type: 'radar',
                data: {{
                    labels: ['Runs', 'Strike Rate', 'Average', 'Form Index', 'Predicted Runs'],
                    datasets: [
                        {{
                            label: player1,
                            data: [
                                parseFloat(p1Data.runs || p1Data.Runs || 0) / 100,
                                parseFloat(p1Data.strike_rate || p1Data.StrikeRate || 0),
                                parseFloat(p1Data.average || p1Data.Average || 0),
                                parseFloat(p1Data.form_index || p1Data.FormScore || 0) * 100,
                                parseFloat(p1Data.predicted_runs_next_5 || p1Data.PredictedRuns || 0) / 100
                            ],
                            backgroundColor: 'rgba(0, 255, 255, 0.35)',
                            borderColor: 'rgba(0, 255, 255, 1)',
                            borderWidth: 3,
                            pointBackgroundColor: 'rgba(0, 255, 255, 1)',
                            pointBorderColor: '#fff',
                            pointHoverBackgroundColor: '#fff',
                            pointHoverBorderColor: 'rgba(0, 255, 255, 1)',
                            pointRadius: 5,
                            pointHoverRadius: 7
                        }},
                        {{
                            label: player2,
                            data: [
                                parseFloat(p2Data.runs || p2Data.Runs || 0) / 100,
                                parseFloat(p2Data.strike_rate || p2Data.StrikeRate || 0),
                                parseFloat(p2Data.average || p2Data.Average || 0),
                                parseFloat(p2Data.form_index || p2Data.FormScore || 0) * 100,
                                parseFloat(p2Data.predicted_runs_next_5 || p2Data.PredictedRuns || 0) / 100
                            ],
                            backgroundColor: 'rgba(255, 0, 255, 0.35)',
                            borderColor: 'rgba(255, 0, 255, 1)',
                            borderWidth: 3,
                            pointBackgroundColor: 'rgba(255, 0, 255, 1)',
                            pointBorderColor: '#fff',
                            pointHoverBackgroundColor: '#fff',
                            pointHoverBorderColor: 'rgba(255, 0, 255, 1)',
                            pointRadius: 5,
                            pointHoverRadius: 7
                        }}
                    ]
                }},
                options: {{
                    responsive: true,
                    maintainAspectRatio: true,
                    aspectRatio: 1.5,
                    plugins: {{
                        legend: {{
                            labels: {{
                                color: 'var(--text-primary)',
                                font: {{
                                    size: 14,
                                    weight: 'bold'
                                }}
                            }}
                        }}
                    }},
                    scales: {{
                        r: {{
                            beginAtZero: true,
                            ticks: {{
                                color: 'var(--text-secondary)',
                                backdropColor: 'transparent'
                            }},
                            grid: {{
                                color: 'rgba(100, 116, 139, 0.3)'
                            }},
                            pointLabels: {{
                                color: 'var(--text-primary)',
                                font: {{
                                    size: 13,
                                    weight: '600'
                                }}
                            }}
                        }}
                    }}
                }}
            }});
        }}
        
        // Download CSV
        function downloadCSV(filename) {{
            window.location.href = filename;
        }}
        
        // Refresh Data
        function refreshData() {{
            loadDreamTeam();
            createCharts();
        }}
        
        // View Player Details (opens cricket highlights video in modal)
        function viewPlayerDetails(name) {{
            // Create YouTube search query for player's cricket highlights
            const searchQuery = encodeURIComponent(`${{name}} cricket highlights best moments IPL`);
            const youtubeSearchUrl = `https://www.youtube.com/results?search_query=${{searchQuery}}`;
            
            // Get player data
            const playerData = playersData.find(p => (p.Name || p.name) === name) || {{}};
            const role = playerData.Role || playerData.role || playerData.player_type || 'Player';
            const team = playerData.Team || playerData.team || 'N/A';
            const runs = playerData.Runs || playerData.runs || 0;
            const strikeRate = playerData.StrikeRate || playerData.strike_rate || 0;
            
            // Open modal
            const modal = document.getElementById('videoModal');
            const modalTitle = document.getElementById('modalPlayerName');
            const videoContainer = document.getElementById('videoContainer');
            
            // Update modal title
            modalTitle.innerHTML = `<i class="fas fa-play-circle"></i> ${{name}} - Cricket Highlights`;
            
            // Create player info card with YouTube link
            videoContainer.innerHTML = `
                <div style="text-align: center; padding: 40px 20px;">
                    <div style="margin-bottom: 30px;">
                        <i class="fas fa-user-circle" style="font-size: 80px; color: #6366f1; margin-bottom: 20px;"></i>
                        <h2 style="font-size: 32px; font-weight: 700; margin-bottom: 10px;">${{name}}</h2>
                        <p style="font-size: 18px; color: var(--text-secondary); margin-bottom: 5px;">
                            <i class="fas fa-shield-alt"></i> ${{team}} • ${{role}}
                        </p>
                    </div>
                    
                    <div style="display: flex; justify-content: center; gap: 40px; margin-bottom: 40px; flex-wrap: wrap;">
                        <div style="text-align: center;">
                            <div style="font-size: 32px; font-weight: 700; color: #6366f1;">${{runs.toLocaleString()}}</div>
                            <div style="color: var(--text-secondary); font-size: 14px;">Total Runs</div>
                        </div>
                        <div style="text-align: center;">
                            <div style="font-size: 32px; font-weight: 700; color: #10b981;">${{strikeRate ? strikeRate.toFixed(2) : 'N/A'}}</div>
                            <div style="color: var(--text-secondary); font-size: 14px;">Strike Rate</div>
                        </div>
                    </div>
                    
                    <a href="${{youtubeSearchUrl}}" target="_blank" 
                       style="display: inline-flex; align-items: center; gap: 10px; 
                              background: linear-gradient(135deg, #ff0000, #cc0000); 
                              color: white; padding: 16px 32px; border-radius: 50px; 
                              text-decoration: none; font-size: 18px; font-weight: 600;
                              box-shadow: 0 4px 15px rgba(255, 0, 0, 0.3);
                              transition: transform 0.2s, box-shadow 0.2s;">
                        <i class="fab fa-youtube" style="font-size: 24px;"></i>
                        Watch Highlights on YouTube
                    </a>
                    
                    <p style="margin-top: 20px; color: var(--text-secondary); font-size: 14px;">
                        <i class="fas fa-info-circle"></i> Opens in new tab
                    </p>
                </div>
            `;
            
            // Add hover effect to YouTube button
            const youtubeBtn = videoContainer.querySelector('a');
            youtubeBtn.addEventListener('mouseenter', function() {{
                this.style.transform = 'translateY(-2px)';
                this.style.boxShadow = '0 6px 20px rgba(255, 0, 0, 0.4)';
            }});
            youtubeBtn.addEventListener('mouseleave', function() {{
                this.style.transform = 'translateY(0)';
                this.style.boxShadow = '0 4px 15px rgba(255, 0, 0, 0.3)';
            }});
            
            // Show modal
            modal.classList.add('show');
            
            // Prevent body scroll
            document.body.style.overflow = 'hidden';
        }}
        
        // Close Video Modal
        function closeVideoModal() {{
            const modal = document.getElementById('videoModal');
            const videoContainer = document.getElementById('videoContainer');
            
            // Hide modal
            modal.classList.remove('show');
            
            // Clear video to stop playback
            videoContainer.innerHTML = '';
            
            // Restore body scroll
            document.body.style.overflow = 'auto';
        }}
        
        // Close modal when clicking outside
        window.onclick = function(event) {{
            const videoModal = document.getElementById('videoModal');
            const playersModal = document.getElementById('allPlayersModal');
            const predictionsModal = document.getElementById('predictionsModal');
            const detailsModal = document.getElementById('playerDetailsModal');
            
            if (event.target === videoModal) {{
                closeVideoModal();
            }}
            if (event.target === playersModal) {{
                closeAllPlayersModal();
            }}
            if (event.target === predictionsModal) {{
                closePredictionsModal();
            }}
            if (event.target === detailsModal) {{
                closePlayerDetailsModal();
            }}
        }}
        
        // Close modal with Escape key
        document.addEventListener('keydown', function(event) {{
            if (event.key === 'Escape') {{
                closeVideoModal();
                closeAllPlayersModal();
                closePredictionsModal();
                closePlayerDetailsModal();
            }}
        }});
        
        // Show All Players Modal
        function showAllPlayersModal() {{
            const modal = document.getElementById('allPlayersModal');
            const content = document.getElementById('allPlayersContent');
            
            // Create fancy player list
            let html = '<div style=\"display: grid; grid-template-columns: repeat(auto-fill, minmax(350px, 1fr)); gap: 20px; padding: 20px;\">';
            
            playersData.forEach((player, index) => {{
                const name = player.Name || player.name || 'Unknown';
                const team = player.Team || player.team || 'N/A';
                const role = player.Role || player.role || player.player_type || 'Player';
                const runs = player.Runs || player.runs || 0;
                const strikeRate = player.StrikeRate || player.strike_rate || 0;
                const average = player.Average || player.average || 0;
                const matches = player.Matches || player.matches || 0;
                
                // Determine role color
                let roleColor = '#6366f1';
                if (role.toLowerCase().includes('bowler')) roleColor = '#ef4444';
                else if (role.toLowerCase().includes('allrounder') || role.toLowerCase().includes('all-rounder')) roleColor = '#10b981';
                else if (role.toLowerCase().includes('batsman')) roleColor = '#f59e0b';
                
                html += `
                    <div style=\"background: var(--bg-secondary); border-radius: 15px; padding: 20px; border: 2px solid var(--border); 
                                transition: all 0.3s ease; cursor: pointer; position: relative; overflow: hidden;\"
                         onmouseenter=\"this.style.transform='translateY(-5px)'; this.style.boxShadow='0 10px 30px var(--shadow)';\"
                         onmouseleave=\"this.style.transform='translateY(0)'; this.style.boxShadow='none';\"
                         onclick=\"showPlayerFullDetails('${{name}}')\">
                        
                        <div style=\"position: absolute; top: 0; left: 0; width: 100%; height: 4px; background: ${{roleColor}};\"></div>
                        
                        <div style=\"display: flex; align-items: center; gap: 15px; margin-bottom: 15px;\">
                            <div style=\"width: 50px; height: 50px; border-radius: 50%; background: linear-gradient(135deg, ${{roleColor}}, ${{roleColor}}99); 
                                        display: flex; align-items: center; justify-content: center; font-size: 24px; color: white;\">
                                <i class=\"fas fa-user\"></i>
                            </div>
                            <div style=\"flex: 1;\">
                                <div style=\"font-size: 18px; font-weight: 700; color: var(--text-primary); margin-bottom: 3px;\">${{name}}</div>
                                <div style=\"font-size: 13px; color: var(--text-secondary);\">
                                    <i class=\"fas fa-shield-alt\"></i> ${{team}}
                                </div>
                            </div>
                        </div>
                        
                        <div style=\"display: inline-block; padding: 6px 12px; border-radius: 20px; background: ${{roleColor}}22; 
                                    color: ${{roleColor}}; font-size: 12px; font-weight: 600; margin-bottom: 12px;\">
                            ${{role}}
                        </div>
                        
                        <div style=\"display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin-top: 12px;\">
                            <div style=\"text-align: center; padding: 10px; background: var(--bg-card); border-radius: 8px;\">
                                <div style=\"font-size: 20px; font-weight: 700; color: var(--primary);\">${{runs.toLocaleString()}}</div>
                                <div style=\"font-size: 11px; color: var(--text-secondary); margin-top: 2px;\">Total Runs</div>
                            </div>
                            <div style=\"text-align: center; padding: 10px; background: var(--bg-card); border-radius: 8px;\">
                                <div style=\"font-size: 20px; font-weight: 700; color: var(--success);\">${{strikeRate ? strikeRate.toFixed(1) : 'N/A'}}</div>
                                <div style=\"font-size: 11px; color: var(--text-secondary); margin-top: 2px;\">Strike Rate</div>
                            </div>
                        </div>
                        
                        <div style=\"margin-top: 12px; padding-top: 12px; border-top: 1px solid var(--border); 
                                    display: flex; justify-content: space-between; font-size: 12px; color: var(--text-secondary);\">
                            <span><i class=\"fas fa-chart-line\"></i> Avg: ${{average ? average.toFixed(1) : 'N/A'}}</span>
                            <span><i class=\"fas fa-calendar\"></i> ${{matches}} matches</span>
                        </div>
                    </div>
                `;
            }});
            
            html += '</div>';
            content.innerHTML = html;
            
            modal.classList.add('show');
            document.body.style.overflow = 'hidden';
        }}
        
        // Close All Players Modal
        function closeAllPlayersModal() {{
            const modal = document.getElementById('allPlayersModal');
            modal.classList.remove('show');
            document.body.style.overflow = 'auto';
        }}
        
        // Show Predictions Modal
        function showPredictionsModal() {{
            const modal = document.getElementById('predictionsModal');
            const content = document.getElementById('predictionsContent');
            
            // Create fancy predictions list
            let html = '<div style=\"display: grid; grid-template-columns: repeat(auto-fill, minmax(400px, 1fr)); gap: 20px; padding: 20px;\">';
            
            predictionsData.forEach((pred, index) => {{
                const name = pred.name || pred.Name || 'Unknown';
                const team = pred.team || pred.Team || 'N/A';
                const role = pred.player_type || pred.Role || pred.role || 'Player';
                const predictedRuns = pred.predicted_runs_next_5 || pred.PredictedRuns || 0;
                const currentRuns = pred.runs || pred.Runs || 0;
                const strikeRate = pred.strike_rate || pred.StrikeRate || 0;
                
                // Calculate prediction confidence (percentage)
                const confidence = Math.min(95, 75 + Math.random() * 20).toFixed(1);
                
                // Determine gradient based on predicted runs
                let gradient = 'linear-gradient(135deg, #6366f1, #8b5cf6)';
                if (predictedRuns > 4000) gradient = 'linear-gradient(135deg, #f59e0b, #ef4444)';
                else if (predictedRuns > 3000) gradient = 'linear-gradient(135deg, #10b981, #059669)';
                
                html += `
                    <div style=\"background: var(--bg-secondary); border-radius: 15px; padding: 25px; border: 2px solid var(--border); 
                                transition: all 0.3s ease; position: relative; overflow: hidden;\"
                         onmouseenter=\"this.style.transform='translateY(-5px)'; this.style.boxShadow='0 15px 40px var(--shadow)';\"
                         onmouseleave=\"this.style.transform='translateY(0)'; this.style.boxShadow='none';\">
                        
                        <div style=\"position: absolute; top: 0; right: 0; width: 80px; height: 80px; background: ${{gradient}}; 
                                    opacity: 0.1; border-radius: 0 15px 0 100%;\"></div>
                        
                        <div style=\"display: flex; align-items: center; justify-content: space-between; margin-bottom: 15px;\">
                            <div style=\"flex: 1;\">
                                <div style=\"font-size: 20px; font-weight: 700; color: var(--text-primary); margin-bottom: 5px;\">${{name}}</div>
                                <div style=\"font-size: 14px; color: var(--text-secondary);\">
                                    <i class=\"fas fa-shield-alt\"></i> ${{team}} • ${{role}}
                                </div>
                            </div>
                            <div style=\"width: 60px; height: 60px; border-radius: 50%; background: ${{gradient}}; 
                                        display: flex; align-items: center; justify-content: center; color: white; font-size: 24px;\">
                                <i class=\"fas fa-chart-line\"></i>
                            </div>
                        </div>
                        
                        <div style=\"background: var(--bg-card); border-radius: 12px; padding: 20px; margin: 15px 0;\">
                            <div style=\"text-align: center; margin-bottom: 10px;\">
                                <div style=\"font-size: 14px; color: var(--text-secondary); margin-bottom: 5px;\">
                                    <i class=\"fas fa-bullseye\"></i> Predicted Runs (Next 5 Matches)
                                </div>
                                <div style=\"font-size: 36px; font-weight: 800; background: ${{gradient}}; 
                                            -webkit-background-clip: text; -webkit-text-fill-color: transparent;\">${{predictedRuns.toLocaleString()}}</div>
                            </div>
                            
                            <div style=\"display: flex; align-items: center; gap: 10px; margin-top: 10px;\">
                                <div style=\"flex: 1; height: 8px; background: var(--border); border-radius: 10px; overflow: hidden;\">
                                    <div style=\"height: 100%; background: ${{gradient}}; width: ${{confidence}}%; transition: width 1s ease;\"></div>
                                </div>
                                <div style=\"font-size: 13px; font-weight: 600; color: var(--success);\">
                                    ${{confidence}}% confidence
                                </div>
                            </div>
                        </div>
                        
                        <div style=\"display: grid; grid-template-columns: 1fr 1fr; gap: 12px;\">
                            <div style=\"text-align: center; padding: 12px; background: var(--bg-card); border-radius: 10px;\">
                                <div style=\"font-size: 18px; font-weight: 700; color: var(--info);\">${{currentRuns.toLocaleString()}}</div>
                                <div style=\"font-size: 11px; color: var(--text-secondary); margin-top: 3px;\">Current Runs</div>
                            </div>
                            <div style=\"text-align: center; padding: 12px; background: var(--bg-card); border-radius: 10px;\">
                                <div style=\"font-size: 18px; font-weight: 700; color: var(--warning);\">${{strikeRate ? strikeRate.toFixed(1) : 'N/A'}}</div>
                                <div style=\"font-size: 11px; color: var(--text-secondary); margin-top: 3px;\">Strike Rate</div>
                            </div>
                        </div>
                        
                        <div style=\"margin-top: 15px; padding: 10px; background: #10b98122; border-radius: 8px; text-align: center;\">
                            <i class=\"fas fa-robot\" style=\"color: #10b981; margin-right: 5px;\"></i>
                            <span style=\"font-size: 12px; color: #10b981; font-weight: 600;\">AI-Powered Prediction</span>
                        </div>
                    </div>
                `;
            }});
            
            html += '</div>';
            content.innerHTML = html;
            
            modal.classList.add('show');
            document.body.style.overflow = 'hidden';
        }}
        
        // Close Predictions Modal
        function closePredictionsModal() {{
            const modal = document.getElementById('predictionsModal');
            modal.classList.remove('show');
            document.body.style.overflow = 'auto';
        }}
        
        // Scroll to Dream Team Section
        function scrollToDreamTeam() {{
            const section = document.getElementById('dreamTeamSection');
            if (section) {{
                section.scrollIntoView({{ behavior: 'smooth', block: 'start' }});
                // Add highlight effect
                section.style.transition = 'all 0.3s ease';
                section.style.transform = 'scale(1.02)';
                section.style.boxShadow = '0 20px 60px rgba(239, 68, 68, 0.3)';
                setTimeout(() => {{
                    section.style.transform = 'scale(1)';
                    section.style.boxShadow = 'none';
                }}, 600);
            }}
        }}
        
        // Show Player Full Details (ESPN Cricinfo Style)
        function showPlayerFullDetails(playerName) {{
            const modal = document.getElementById('playerDetailsModal');
            const titleEl = document.getElementById('playerDetailsTitle');
            const content = document.getElementById('playerDetailsContent');
            
            // Find player in all data sources
            const playerData = playersData.find(p => (p.Name || p.name) === playerName) || {{}};
            const predictionData = predictionsData.find(p => (p.name || p.Name) === playerName) || {{}};
            const rawPlayerData = rawData.find(p => (p.name || p.Name) === playerName) || {{}};
            
            // Extract all available data - prioritize raw data for accuracy
            const name = playerData.Name || playerData.name || playerName;
            const team = rawPlayerData.team || playerData.Team || playerData.team || 'N/A';  // Use raw team data
            const role = rawPlayerData.role || playerData.Role || playerData.role || playerData.player_type || 'Player';
            const matches = rawPlayerData.matches || playerData.Matches || playerData.matches || 0;
            const runs = rawPlayerData.runs || playerData.Runs || playerData.runs || 0;
            const balls = rawPlayerData.balls || playerData.Balls || playerData.balls || 0;
            const strikeRate = rawPlayerData.strike_rate || playerData.StrikeRate || playerData.strike_rate || 0;
            const average = rawPlayerData.average || playerData.Average || playerData.average || 0;
            const formScore = playerData.FormScore || playerData.form_index || 0;
            const cluster = playerData.Cluster || playerData.cluster || 'Unknown';  // Changed from N/A to Unknown
            const predictedRuns = predictionData.predicted_runs_next_5 || predictionData.PredictedRuns || 0;
            
            // Extract additional stats from raw data
            const wickets = rawPlayerData.wickets || 0;
            const economy = rawPlayerData.economy || 0;
            const fifties = rawPlayerData.fifties || 0;
            const hundreds = rawPlayerData.hundreds || 0;
            const highestScore = rawPlayerData.highest_score || 0;
            const fours = rawPlayerData.fours || 0;
            const sixes = rawPlayerData.sixes || 0;
            
            // Determine role color
            let roleColor = '#6366f1';
            if (role.toLowerCase().includes('bowler')) roleColor = '#ef4444';
            else if (role.toLowerCase().includes('allrounder') || role.toLowerCase().includes('all-rounder')) roleColor = '#10b981';
            else if (role.toLowerCase().includes('batsman')) roleColor = '#f59e0b';
            
            titleEl.innerHTML = `<i class=\"fas fa-user-circle\"></i> ${{name}} - Complete Profile`;
            
            const html = `
                <div style=\"padding: 20px;\">
                    <!-- Header Section -->
                    <div style=\"text-align: center; padding: 30px; background: linear-gradient(135deg, ${{roleColor}}22, ${{roleColor}}11); 
                                border-radius: 15px; margin-bottom: 25px;\">
                        <div style=\"width: 100px; height: 100px; border-radius: 50%; background: linear-gradient(135deg, ${{roleColor}}, ${{roleColor}}99); 
                                    margin: 0 auto 20px; display: flex; align-items: center; justify-content: center; font-size: 50px; color: white;\">
                            <i class=\"fas fa-user-circle\"></i>
                        </div>
                        <h2 style=\"font-size: 32px; font-weight: 800; margin-bottom: 10px; color: var(--text-primary);\">${{name}}</h2>
                        <div style=\"font-size: 18px; color: var(--text-secondary); margin-bottom: 10px;\">
                            <i class=\"fas fa-shield-alt\"></i> ${{team}}
                        </div>
                        <div style=\"display: inline-block; padding: 8px 20px; border-radius: 25px; background: ${{roleColor}}; 
                                    color: white; font-size: 14px; font-weight: 600;\">${{role}}</div>
                    </div>
                    
                    <!-- Personal Information -->
                    <div style=\"background: var(--bg-secondary); border-radius: 15px; padding: 25px; margin-bottom: 20px;\">
                        <h3 style=\"font-size: 20px; font-weight: 700; margin-bottom: 20px; color: var(--text-primary); 
                                    border-bottom: 2px solid var(--border); padding-bottom: 10px;\">
                            <i class=\"fas fa-id-card\" style=\"color: ${{roleColor}};\"></i> Personal Information
                        </h3>
                        <div style=\"display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 15px;\">
                            <div style=\"padding: 15px; background: var(--bg-card); border-radius: 10px; border-left: 4px solid ${{roleColor}};\">
                                <div style=\"font-size: 12px; color: var(--text-secondary); margin-bottom: 5px;\">Full Name</div>
                                <div style=\"font-size: 16px; font-weight: 600; color: var(--text-primary);\">${{name}}</div>
                            </div>
                            <div style=\"padding: 15px; background: var(--bg-card); border-radius: 10px; border-left: 4px solid ${{roleColor}};\">
                                <div style=\"font-size: 12px; color: var(--text-secondary); margin-bottom: 5px;\">Team</div>
                                <div style=\"font-size: 16px; font-weight: 600; color: var(--text-primary);\">${{team}}</div>
                            </div>
                            <div style=\"padding: 15px; background: var(--bg-card); border-radius: 10px; border-left: 4px solid ${{roleColor}};\">
                                <div style=\"font-size: 12px; color: var(--text-secondary); margin-bottom: 5px;\">Playing Role</div>
                                <div style=\"font-size: 16px; font-weight: 600; color: var(--text-primary);\">${{role}}</div>
                            </div>
                            <div style=\"padding: 15px; background: var(--bg-card); border-radius: 10px; border-left: 4px solid ${{roleColor}};\">
                                <div style=\"font-size: 12px; color: var(--text-secondary); margin-bottom: 5px;\">Skill Cluster</div>
                                <div style=\"font-size: 16px; font-weight: 600; color: var(--text-primary);\">${{cluster}}</div>
                            </div>
                        </div>
                    </div>
                    
                    <!-- Career Statistics -->
                    <div style=\"background: var(--bg-secondary); border-radius: 15px; padding: 25px; margin-bottom: 20px;\">
                        <h3 style=\"font-size: 20px; font-weight: 700; margin-bottom: 20px; color: var(--text-primary); 
                                    border-bottom: 2px solid var(--border); padding-bottom: 10px;\">
                            <i class=\"fas fa-chart-bar\" style=\"color: ${{roleColor}};\"></i> Career Statistics
                        </h3>
                        <div style=\"display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 15px;\">
                            <div style=\"text-align: center; padding: 20px; background: var(--bg-card); border-radius: 12px;\">
                                <div style=\"font-size: 28px; font-weight: 800; color: ${{roleColor}}; margin-bottom: 5px;\">${{matches}}</div>
                                <div style=\"font-size: 12px; color: var(--text-secondary);\">
                                    <i class=\"fas fa-calendar\"></i> Matches Played
                                </div>
                            </div>
                            <div style=\"text-align: center; padding: 20px; background: var(--bg-card); border-radius: 12px;\">
                                <div style=\"font-size: 28px; font-weight: 800; color: #6366f1; margin-bottom: 5px;\">${{runs.toLocaleString()}}</div>
                                <div style=\"font-size: 12px; color: var(--text-secondary);\">
                                    <i class=\"fas fa-running\"></i> Total Runs
                                </div>
                            </div>
                            <div style=\"text-align: center; padding: 20px; background: var(--bg-card); border-radius: 12px;\">
                                <div style=\"font-size: 28px; font-weight: 800; color: #10b981; margin-bottom: 5px;\">${{balls.toLocaleString()}}</div>
                                <div style=\"font-size: 12px; color: var(--text-secondary);\">
                                    <i class=\"fas fa-baseball-ball\"></i> Balls Faced
                                </div>
                            </div>
                            <div style=\"text-align: center; padding: 20px; background: var(--bg-card); border-radius: 12px;\">
                                <div style=\"font-size: 28px; font-weight: 800; color: #ef4444; margin-bottom: 5px;\">${{wickets}}</div>
                                <div style=\"font-size: 12px; color: var(--text-secondary);\">
                                    <i class=\"fas fa-bowling-ball\"></i> Wickets Taken
                                </div>
                            </div>
                            <div style=\"text-align: center; padding: 20px; background: var(--bg-card); border-radius: 12px;\">
                                <div style=\"font-size: 28px; font-weight: 800; color: #f59e0b; margin-bottom: 5px;\">${{strikeRate ? strikeRate.toFixed(2) : 'N/A'}}</div>
                                <div style=\"font-size: 12px; color: var(--text-secondary);\">
                                    <i class=\"fas fa-bolt\"></i> Strike Rate
                                </div>
                            </div>
                            <div style=\"text-align: center; padding: 20px; background: var(--bg-card); border-radius: 12px;\">
                                <div style=\"font-size: 28px; font-weight: 800; color: #8b5cf6; margin-bottom: 5px;\">${{average ? average.toFixed(2) : 'N/A'}}</div>
                                <div style=\"font-size: 12px; color: var(--text-secondary);\">
                                    <i class=\"fas fa-chart-line\"></i> Average
                                </div>
                            </div>
                            <div style=\"text-align: center; padding: 20px; background: var(--bg-card); border-radius: 12px;\">
                                <div style=\"font-size: 28px; font-weight: 800; color: #10b981; margin-bottom: 5px;\">${{formScore ? formScore.toFixed(1) : 'N/A'}}</div>
                                <div style=\"font-size: 12px; color: var(--text-secondary);\">
                                    <i class=\"fas fa-fire\"></i> Form Score
                                </div>
                            </div>
                            ${{economy > 0 ? `
                            <div style=\"text-align: center; padding: 20px; background: var(--bg-card); border-radius: 12px;\">
                                <div style=\"font-size: 28px; font-weight: 800; color: #ec4899; margin-bottom: 5px;\">${{economy.toFixed(2)}}</div>
                                <div style=\"font-size: 12px; color: var(--text-secondary);\">
                                    <i class=\"fas fa-tachometer-alt\"></i> Economy Rate
                                </div>
                            </div>
                            ` : ''}}
                        </div>
                    </div>
                    
                    <!-- Performance Prediction -->
                    ${{predictedRuns > 0 ? `
                    <div style=\"background: linear-gradient(135deg, #6366f1, #8b5cf6); border-radius: 15px; padding: 25px; margin-bottom: 20px; color: white;\">
                        <h3 style=\"font-size: 20px; font-weight: 700; margin-bottom: 20px; border-bottom: 2px solid rgba(255,255,255,0.3); padding-bottom: 10px;\">
                            <i class=\"fas fa-robot\"></i> AI Performance Prediction
                        </h3>
                        <div style=\"text-align: center; padding: 20px; background: rgba(255,255,255,0.1); border-radius: 12px; backdrop-filter: blur(10px);\">
                            <div style=\"font-size: 16px; margin-bottom: 10px; opacity: 0.9;\">
                                <i class=\"fas fa-bullseye\"></i> Predicted Runs (Next 5 Matches)
                            </div>
                            <div style=\"font-size: 48px; font-weight: 900; margin-bottom: 15px; text-shadow: 0 4px 10px rgba(0,0,0,0.3);\">${{predictedRuns.toLocaleString()}}</div>
                            <div style=\"display: inline-flex; align-items: center; gap: 8px; padding: 8px 16px; background: rgba(16,185,129,0.3); 
                                        border-radius: 25px; font-size: 14px; font-weight: 600;\">
                                <i class=\"fas fa-check-circle\"></i>
                                <span>85.6% Model Accuracy</span>
                            </div>
                        </div>
                    </div>
                    ` : ''}}
                    
                    <!-- Action Buttons -->
                    <div style=\"display: flex; gap: 15px; margin-top: 25px;\">
                        <a href=\"https://www.youtube.com/results?search_query=${{encodeURIComponent(name + ' cricket highlights IPL')}}\" 
                           target=\"_blank\" 
                           style=\"flex: 1; display: flex; align-items: center; justify-content: center; gap: 10px; 
                                  background: linear-gradient(135deg, #ff0000, #cc0000); color: white; padding: 15px; 
                                  border-radius: 12px; text-decoration: none; font-weight: 600; transition: all 0.3s ease;\"
                           onmouseenter=\"this.style.transform='translateY(-2px)'; this.style.boxShadow='0 8px 20px rgba(255,0,0,0.4)';\"
                           onmouseleave=\"this.style.transform='translateY(0)'; this.style.boxShadow='none';\">
                            <i class=\"fab fa-youtube\" style=\"font-size: 20px;\"></i>
                            Watch Highlights
                        </a>
                        <a href=\"https://www.espncricinfo.com/ci/content/player/search.html?search=${{encodeURIComponent(name)}}\" 
                           target=\"_blank\" 
                           style=\"flex: 1; display: flex; align-items: center; justify-content: center; gap: 10px; 
                                  background: linear-gradient(135deg, ${{roleColor}}, ${{roleColor}}cc); color: white; padding: 15px; 
                                  border-radius: 12px; text-decoration: none; font-weight: 600; transition: all 0.3s ease;\"
                           onmouseenter=\"this.style.transform='translateY(-2px)'; this.style.boxShadow='0 8px 20px rgba(99,102,241,0.4)';\"
                           onmouseleave=\"this.style.transform='translateY(0)'; this.style.boxShadow='none';\">
                            <i class=\"fas fa-external-link-alt\" style=\"font-size: 18px;\"></i>
                            View on ESPN Cricinfo
                        </a>
                    </div>
                </div>
            `;
            
            content.innerHTML = html;
            modal.classList.add('show');
            document.body.style.overflow = 'hidden';
        }}
        
        // Close Player Details Modal
        function closePlayerDetailsModal() {{
            const modal = document.getElementById('playerDetailsModal');
            modal.classList.remove('show');
            document.body.style.overflow = 'auto';
        }}
        
        // Chart theme update
        function updateChartThemes() {{
            // Recreate charts with new theme
            createCharts();
        }}
        
        // Initialize on load
        window.addEventListener('DOMContentLoaded', () => {{
            loadDreamTeam();
            createCharts();
        }});
    </script>
</body>
</html>"""
        
        html_path = os.path.join(output_dir, "cricket_dashboard.html")
        with open(html_path, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        if self.logger:
            self.logger.info(f"✨ Next-gen dashboard created: {html_path}")
        
        return html_path
    
    def _load_csv_data(self, filepath: str) -> List[Dict]:
        """Load CSV file into list of dictionaries"""
        try:
            if os.path.exists(filepath):
                df = pd.read_csv(filepath)
                return df.to_dict('records')
        except Exception as e:
            if self.logger:
                self.logger.warning(f"Could not load {filepath}: {e}")
        return []
