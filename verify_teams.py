"""
Verify IPL 2024 team assignments are correct
"""
from scraper import CricketScraper

scraper = CricketScraper(use_real_data=True)

# Test key players and their expected teams
test_cases = [
    ('Virat Kohli', 'RCB'),
    ('Rohit Sharma', 'MI'),
    ('MS Dhoni', 'CSK'),
    ('KL Rahul', 'LSG'),
    ('Shreyas Iyer', 'KKR'),
    ('Hardik Pandya', 'MI'),
    ('Faf du Plessis', 'RCB'),
    ('Pat Cummins', 'SRH'),
    ('Shubman Gill', 'GT'),
    ('Sanju Samson', 'RR'),
    ('Ravindra Jadeja', 'CSK'),
    ('Andre Russell', 'KKR'),
    ('Glenn Maxwell', 'RCB'),
    ('Rashid Khan', 'GT'),
    ('Yuzvendra Chahal', 'RR'),
]

print("\n" + "="*70)
print("IPL 2024 TEAM VERIFICATION")
print("="*70)
print(f"{'Player':<25} {'Expected Team':<15} {'Actual Team':<15} {'Status':<10}")
print("-"*70)

all_correct = True
for player_name, expected_team in test_cases:
    try:
        data = scraper.scrape_player_stats(player_name)
        actual_team = data['team']
        status = "✅ PASS" if actual_team == expected_team else "❌ FAIL"
        
        if actual_team != expected_team:
            all_correct = False
        
        print(f"{player_name:<25} {expected_team:<15} {actual_team:<15} {status:<10}")
    except Exception as e:
        print(f"{player_name:<25} {expected_team:<15} {'ERROR':<15} ❌ FAIL")
        all_correct = False

print("="*70)
if all_correct:
    print("✅ ALL TEAMS VERIFIED CORRECTLY!")
else:
    print("❌ SOME TEAMS NEED CORRECTION")
print("="*70)
