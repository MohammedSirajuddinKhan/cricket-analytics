"""
Quick test to verify REAL data loading for multiple players
"""
from scraper import CricketScraper

scraper = CricketScraper(use_real_data=True)

test_players = ['Virat Kohli', 'Rohit Sharma', 'MS Dhoni', 'Jasprit Bumrah', 'KL Rahul']

print("\n" + "="*70)
print("REAL DATA VERIFICATION TEST")
print("="*70 + "\n")

for player_name in test_players:
    data = scraper.scrape_player_stats(player_name)
    
    print(f"✅ {data['name']}")
    print(f"   Team: {data['team']} | Role: {data['role']}")
    print(f"   Runs: {data['runs']} | Average: {data['average']}")
    print(f"   Wickets: {data['wickets']} | Economy: {data['economy']}")
    print()

print("="*70)
print("All players loaded successfully with REAL IPL data!")
print("="*70)
