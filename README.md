# Cricket Player Trends Analyzer 🏏

**A Complete Python Final-Year Project for Cricket Analytics**

Automated web scraping, data analysis, performance prediction, and modern interactive web dashboard for ESPN Cricinfo cricket statistics. Built with production-grade code quality, machine learning, and comprehensive visualizations.

---

## 🎯 Project Overview

This project provides an end-to-end solution for analyzing cricket player performance trends in IPL and T20 tournaments:

- **Web Scraping**: Robust data collection from ESPN Cricinfo with retry logic and Selenium support
- **Data Analysis**: Advanced feature engineering, trend detection, and K-Means clustering
- **ML Prediction**: RandomForest regression for predicting next-match performance
- **Modern Web Dashboard**: Interactive charts, live data visualization with Chart.js
- **Production Quality**: Error handling, logging, unit tests, and OOP design

---

## 📁 Project Structure

```
cricket-analytics/
├── main.py                 # CLI orchestrator - run this!
├── scraper.py             # ESPN Cricinfo web scraper
├── analyzer.py            # Data processing & clustering
├── predictor.py           # ML performance prediction
├── utils.py               # Helper functions & config
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── .gitignore            # Git ignore rules
│
├── data/
│   ├── raw/              # Scraped raw data (JSON/CSV)
│   ├── processed/        # Cleaned & analyzed data
│   └── sample/           # Sample IPL 2024 data (20 players)
│       └── sample_data.csv
│
├── outputs/              # Generated files
│   ├── predictions.csv   # ML predictions
│   ├── players.csv       # Player statistics table
│   ├── trends.csv        # Time series data
│   ├── dream_team.csv    # Top 11 predicted XI
│   ├── cricket_dashboard.html  # Interactive web dashboard
│   └── *.png             # Visualizations
│
├── logs/                 # Application logs
│   └── app_YYYYMMDD.log
│
└── tests/                # Unit tests
    └── test_suite.py
```

---

## 🚀 Quick Start

### ⚡ SIMPLEST METHOD (Recommended!)

**Just want to see it work? No command-line arguments needed!**

#### Windows Users (Easiest):
1. Double-click **`RUN_ME.bat`** ✨
2. Wait for the magic to happen... ☕
3. Dashboard opens automatically in your browser! 🎉

#### All Platforms:
```bash
python run.py
```

**That's it!** The single command above will:
- ✅ Scrape real-time data from ESPN Cricinfo
- ✅ Analyze player performance & trends
- ✅ Generate ML predictions
- ✅ Create and auto-open interactive dashboard in browser

---

### 📋 Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Google Chrome (for Selenium scraping - optional)
- Internet connection (for web scraping)

### Installation

```bash
# 1. Clone/Download the project
cd cricket-analytics

# 2. Create virtual environment (recommended)
python -m venv venv

# Activate on Windows:
venv\Scripts\activate

# Activate on Mac/Linux:
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt
```

---

### 🎯 Advanced Usage (CLI Options)

**For power users who want more control:**

```bash
# Full pipeline with default settings
python main.py --all

# Run without auto-opening dashboard
python main.py --all --no-open

# Custom series and player count
python main.py --all --series IPL2025 --players 100

# Use Selenium for more robust scraping
python main.py --all --selenium
```

**Output**: 
- Check `outputs/` folder for CSV files and visualizations
- **Dashboard automatically opens** in your browser with interactive charts
- Live analytics and predictions ready to explore!

---

## 📊 Usage Examples

### 📊 Interactive Web Dashboard

**The project automatically opens a modern interactive dashboard in your browser!**

```bash
# Run and auto-open dashboard
python main.py --all
```

**What you get:**
1. **Modern Web Dashboard** - Interactive charts powered by Chart.js
2. **Live Data Visualization** - Real-time player statistics and trends
3. **Features**: Dream Team XI, predictions, interactive graphs, player clusters

**View Dashboard with Local Server (Recommended):**

The project includes a professional Python HTTP server (like Node.js live-server) that hosts your dashboard locally:

```bash
# Quick method - Windows users
start_server.bat

# OR - All platforms  
python serve_dashboard.py
```

**Server Features:**
- 🚀 **Auto-finds available port** - No more "port already in use" errors!
- 🌐 **Professional server output** - See exactly what's happening
- 📊 **Request logging** - Monitor all file accesses with timestamps
- ⚡ **Auto-opens browser** - One command to launch everything
- 🔄 **CORS headers** - Proper local development setup
- 📁 **Serves all files** - HTML, CSV, images, everything

**Server will automatically:**
1. Find an available port (8000, or 8001, 8002... if taken)
2. Start serving from `outputs/` directory
3. Open dashboard in your browser
4. Show request logs with timestamps

**Custom port:**
```bash
python serve_dashboard.py --port 8080
```

**Don't auto-open browser:**
```bash
python serve_dashboard.py --no-open
```

See **[SERVER_GUIDE.md](SERVER_GUIDE.md)** for complete documentation.

**Disable auto-open:**
```bash
python main.py --all --no-open
```

### Individual Pipeline Steps

```bash
# 1. Scrape data from ESPN Cricinfo
python main.py --scrape --series IPL2024 --players 50

# 2. Analyze data (cleaning, features, clustering)
python main.py --analyze

# 3. Train ML model and predict performance
python main.py --predict

# 4. Export data files and open dashboard
python main.py --export
```

### Advanced Options

```bash
# Use Selenium for dynamic content (slower)
python main.py --scrape --selenium --series T20WC2024

# Enable debug logging
python main.py --all --log-level DEBUG

# Analyze custom data file
python main.py --analyze --input-file data/custom/my_data.csv
```

---

## 🧪 Core Features

### 1. Web Scraping (`scraper.py`)

**Capabilities**:
- Scrapes batting/bowling stats from ESPN Cricinfo
- Handles 50+ top IPL/T20 players
- Supports multiple series (IPL 2023-2025, T20 WC 2024)
- **Robust**: 3x retries, user-agent rotation, 2-5s delays, Selenium fallback
- Output: JSON + CSV in `data/raw/`

**Scraped Metrics**:
- Runs, balls, average, strike rate, 50s/100s, fours, sixes
- Wickets, economy rate (for all-rounders/bowlers)
- Series, year, highest score

### 2. Data Analysis (`analyzer.py`)

**Processing**:
- **Cleaning**: Missing value imputation (forward-fill), duplicate removal
- **Feature Engineering**:
  - `form_index` = 0.4×runs + 0.3×SR + 0.2×avg + 0.1×boundary%
  - `boundary_pct` = (4s×4 + 6s×6) / total runs × 100
  - Rolling 5-match averages
- **Trend Detection**: Z-score based hot/cold streaks (>1σ = hot, <-1σ = cold)
- **K-Means Clustering**: 4 skill groups (Power Hitters, Anchors, Consistent, Emerging)

**Output**: `data/processed/player_stats.csv`, `metadata.json`

### 3. Performance Prediction (`predictor.py`)

**ML Model**: RandomForestRegressor (100 trees, max_depth=15)

**Features**:
- Historical stats: matches, runs, average, strike rate, wickets
- Engineered: form_index, consistency, momentum, experience_factor
- Train/Test: 80/20 split, 5-fold cross-validation

**Predictions**:
- Next 5-match runs for each player
- Confidence intervals (95% based on tree variance)
- Dream Team: Top 11 predicted performers
- Feature importance plot (which stats matter most)

**Evaluation**:
- R² score, MAE, RMSE (saved to `outputs/model_metrics.json`)
- Model saved as `outputs/cricket_predictor_model.pkl`

### 4. Web Dashboard Features

**Generated Files** (`outputs/`):

| File | Description | Columns |
|------|-------------|---------|
| `cricket_dashboard.html` | Interactive web dashboard | - |
| `players.csv` | Main player stats | PlayerID, Name, Team, Runs, StrikeRate, FormScore, Cluster |
| `trends.csv` | Time-series data | PlayerID, Player, Date, Metric (runs/SR/form), Value |
| `predictions_powerbi.csv` | Predictions | Player, Team, CurrentRuns, PredictedRuns |
| `dream_team.csv` | Top 11 XI | Position, Name, Role, PredictedRuns |

**Dashboard Features**:

1. **Interactive Charts**:
   - Form Index Bar Chart - Top 10 players visualization
   - Team Runs Pie Chart - Distribution across teams
   - Strike Rate Scatter Plot - Performance analysis
   - Player Clusters Polar Chart - Skill-based grouping

2. **Live Data Tables**:
   - Dream Team XI with rankings
   - Player statistics
   - Performance predictions
   - Real-time filtering and sorting

3. **Modern UI/UX**:
   - Chart.js powered interactive visualizations
   - Responsive design (mobile-friendly)
   - Gradient backgrounds and smooth animations
   - One-click CSV downloads
   - **Line Chart**: `trends[Date]` × `trends[Value]` (filter by `trends[Metric]`)
   - **Bar Chart**: Top 10 by FormScore
   - **Scatter**: StrikeRate × Average (size by Runs, color by Cluster)
   - **Table**: `dream_team` with conditional formatting

---

## 📈 Sample Outputs

### Visualizations Generated

1. **`top_players_form.png`**: Top 10 players by form index (bar chart)
2. **`cluster_distribution.png`**: Player skill clusters breakdown
3. **`performance_scatter.png`**: Strike Rate vs Average (clustered)
4. **`form_trends.png`**: Form index trends over years (line chart)
5. **`feature_importance.png`**: Top 15 ML features for prediction
6. **`top_predicted_performers.png`**: Next-match predictions (top 15)

### Sample Dream Team Output

```
Position | Name              | Role            | Predicted Runs
---------|-------------------|-----------------|---------------
1        | Jos Buttler       | Batsman         | 485
2        | Virat Kohli       | Batsman         | 472
3        | Rohit Sharma      | Batsman         | 468
4        | David Warner      | Batsman         | 461
5        | Suryakumar Yadav  | Finisher        | 445
6        | Hardik Pandya     | All-Rounder     | 398
7        | Ravindra Jadeja   | All-Rounder     | 365
8        | Andre Russell     | All-Rounder     | 342
9        | Rashid Khan       | Bowler          | 302
10       | Jasprit Bumrah    | Bowler          | 285
11       | Yuzvendra Chahal  | Bowler          | 268
```

---

## 🧪 Testing

Run unit tests:

```bash
python -m unittest tests/test_suite.py -v
```

**Tested Functions**:
- Data loading & cleaning
- Feature computation
- Model training & prediction
- CSV export
- Error handling

---

## 🛡️ Error Handling & Logging

**Logging Levels**:
- `INFO`: Pipeline progress, completion messages
- `WARNING`: Missing data, failed retries
- `ERROR`: Critical failures, file not found
- `DEBUG`: Detailed scraping/ML internals

**Logs Location**: `logs/app_YYYYMMDD.log`

**Graceful Failures**:
- Scraping: Retry 3× → skip player → continue
- Analysis: Forward-fill missing values → log warnings
- Prediction: Validate features → use median imputation

---

## 🌟 Key Technologies

| Category | Tools |
|----------|-------|
| **Scraping** | requests, BeautifulSoup4, Selenium, webdriver-manager |
| **Processing** | pandas, numpy, openpyxl |
| **ML** | scikit-learn (RandomForest, KMeans), scipy |
| **Visualization** | matplotlib, seaborn |
| **Config** | python-dotenv, logging |

---

## 🎓 Ethical Considerations

- **Respect robots.txt**: This project includes delays (2-5s) between requests
- **Rate Limiting**: User-agent rotation, retry backoff
- **Fair Use**: Educational/research purposes only
- **No Commercial Use**: Do not redistribute scraped ESPN data

**ESPN Cricinfo Terms**: Ensure compliance with their [Terms of Service](https://www.espncricinfo.com/ci/content/site/company/terms_of_use.html)

---

## 🐛 Troubleshooting

### Common Issues

**1. `ModuleNotFoundError: No module named 'selenium'`**
```bash
pip install -r requirements.txt
```

**2. ChromeDriver Error (Selenium)**
```bash
# webdriver-manager auto-installs ChromeDriver, but if it fails:
# Download manually from https://chromedriver.chromium.org/
# Or: Use --scrape without --selenium flag
```

**3. No Data File Found**
```bash
# Use sample data first:
python main.py --analyze
# This automatically uses data/sample/sample_data.csv
```

**4. Low Prediction Accuracy**
- Increase `--players` count (more data = better model)
- Check `outputs/model_metrics.json` for R² score
- Try different features in `predictor.py:prepare_features()`

---

## 📚 Project Highlights (for Portfolio/Presentation)

✅ **800+ Lines of Production Code**  
✅ **OOP Design**: Classes for Scraper, Analyzer, Predictor  
✅ **CLI Interface**: Argparse with 10+ options  
✅ **ML Pipeline**: Feature engineering → Training → Evaluation → Prediction  
✅ **Error Resilience**: Try/except, retries, logging  
✅ **Type Hints & Docstrings**: All functions documented  
✅ **Visualization**: 6+ matplotlib/seaborn plots  
✅ **Modern Web Dashboard**: Interactive Chart.js visualizations  
✅ **Unit Tests**: 5+ test cases  
✅ **Git-Ready**: .gitignore, requirements.txt, README  

**Use Case**: Sports analytics, player scouting, fantasy cricket predictions, IPL team strategy

---

## 📝 Web Dashboard Preview

```
┌─────────────────────────────────────────────────────────────┐
│  🏏 Cricket Analytics Hub 2026                              │
│  AI-Powered Performance Prediction & Real-Time Analytics    │
├─────────────────────────────────────────────────────────────┤
│  🔴 Live Data from ESPN Cricinfo                            │
│                                                             │
│  ┌──────────────┐ ┌──────────────┐ ┌──────────────┐       │
│  │ 50 Players   │ │ 85.6% R²     │ │ 20 Predictions│       │
│  │ Analyzed     │ │ ML Accuracy  │ │ Generated     │       │
│  └──────────────┘ └──────────────┘ └──────────────┘       │
│                                                             │
│  🏆 Dream Team XI - Top Predicted Performers                │
│  ┌─────────────────────────────────────────────┐           │
│  │ Rank | Player      | Team | Predicted Runs  │           │
│  │  🥇  | Player 1    | MI   | 450             │           │
│  │  🥈  | Player 2    | CSK  | 425             │           │
│  └─────────────────────────────────────────────┘           │
│                                                             │
│  📊 Performance Analytics (Interactive Charts)              │
│  ┌──────────────────┐  ┌──────────────────┐               │
│  │ Form Index       │  │ Team Runs        │               │
│  │ (Bar Chart)      │  │ (Pie Chart)      │               │
│  └──────────────────┘  └──────────────────┘               │
│                                                             │
│  ┌──────────────────┐  ┌──────────────────┐               │
│  │ Strike Rate vs   │  │ Player Clusters  │               │
│  │ Average (Scatter)│  │ (Polar Chart)    │               │
│  └──────────────────┘  └──────────────────┘               │
│  │ Dream Team XI - Predicted Performers   │                │
│  │ (Table with Conditional Formatting)    │                │
│  └────────────────────────────────────────┘                │
└─────────────────────────────────────────────────────────────┘
```

---

## 👨‍💻 Author & License

**Project**: Cricket Player Trends Analyzer  
**Purpose**: Final Year Academic Project  
**License**: MIT License (free for educational use)

**Developed with**:
- Python 3.10+
- Scikit-learn 1.5.0
- Pandas 2.2.2
- Selenium 4.20.0

---

## 🚀 Future Enhancements

- [ ] Add bowling performance prediction (wickets, economy)
- [ ] Incorporate venue/opposition factors in predictions
- [ ] Real-time data updates via ESPN API hooks
- [ ] Flask web dashboard for interactive visualization
- [ ] Deep Learning (LSTM) for time-series forecasting
- [ ] Player comparison tool (head-to-head analysis)

---

## 📞 Support

For issues or questions:
1. Check logs in `logs/app_YYYYMMDD.log`
2. Enable debug mode: `--log-level DEBUG`
3. Verify sample data exists: `data/sample/sample_data.csv`
4. Review this README's Troubleshooting section

---

**Happy Cricket Analytics! 🏏📊**

*Built for students, by students. Made with ❤️ and Python.*
