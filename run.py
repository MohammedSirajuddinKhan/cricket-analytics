"""
🏏 Cricket Analytics - Single-Click Runner
========================================
Just run this file to get real-time ESPN Cricinfo data and see the interactive web dashboard!

Usage:
    python run.py

What it does:
1. Scrapes real cricket data from ESPN Cricinfo
2. Analyzes player performance and trends
3. Generates ML predictions for next match
4. Creates interactive web dashboard and opens it in your browser
"""

import sys
from main import CricketPlayerTrendsAnalyzer


def main():
    """
    One-command solution to run complete cricket analytics pipeline
    """
    print("=" * 70)
    print("🏏 CRICKET ANALYTICS - AUTOMATED PIPELINE")
    print("=" * 70)
    print("\n📊 Starting complete analysis pipeline...")
    print("   ✓ Real-time web scraping from ESPN Cricinfo")
    print("   ✓ Data analysis & player clustering")
    print("   ✓ ML-based performance prediction")
    print("   ✓ Interactive dashboard generation")
    print("\n⏳ This may take a few minutes...\n")
    
    # Initialize the application
    app = CricketPlayerTrendsAnalyzer(log_level="INFO")
    
    try:
        # Run full pipeline with defaults
        # - Series: IPL2024 (can be changed below)
        # - Players: 50 (can be changed below)
        # - Dashboard: Auto-opens in browser
        
        success = app.run_full_pipeline(
            series="IPL2024",          # Change this for different series
            num_players=50,            # Change this to scrape more/fewer players
            open_dashboard=True        # Set to False to disable auto-open
        )
        
        if success:
            print("\n" + "=" * 70)
            print("✅ SUCCESS! Your cricket analytics dashboard is ready!")
            print("=" * 70)
            print("\n📂 Output files location: outputs/")
            print("   • cricket_dashboard.html - Interactive web dashboard")
            print("   • predictions.csv - ML predictions")
            print("   • dream_team.csv - Recommended playing XI")
            print("   • players.csv - Player statistics")
            print("\n🌐 Dashboard should have opened in your browser automatically.")
            print("   If not, open: outputs/cricket_dashboard.html")
            print("\n" + "=" * 70)
            sys.exit(0)
        else:
            print("\n⚠️  Pipeline completed with some warnings.")
            print("Check the logs for details.")
            sys.exit(1)
            
    except KeyboardInterrupt:
        print("\n\n❌ Cancelled by user")
        sys.exit(130)
        
    except Exception as e:
        print(f"\n\n❌ Error: {e}")
        print("\n💡 Troubleshooting tips:")
        print("   1. Check your internet connection (for web scraping)")
        print("   2. Ensure all dependencies are installed: pip install -r requirements.txt")
        print("   3. Check logs/ folder for detailed error messages")
        sys.exit(1)


if __name__ == "__main__":
    main()
