"""
Verify dashboard outputs have correct team assignments
"""
import csv

# Read players.csv
with open('outputs/players.csv', 'r') as f:
    reader = csv.DictReader(f)
    players = list(reader)

# Key players to verify
key_players = {
    'Virat Kohli': 'RCB',
    'Rohit Sharma': 'MI',
    'MS Dhoni': 'CSK',
    'KL Rahul': 'LSG',
    'Shreyas Iyer': 'KKR',
    'Faf du Plessis': 'RCB',
    'Pat Cummins': 'SRH',
    'Shubman Gill': 'GT',
    'Sanju Samson': 'RR',
    'Glenn Maxwell': 'RCB',
}

print("\n" + "="*70)
print("DASHBOARD OUTPUT VERIFICATION")
print("="*70)
print(f"{'Player':<25} {'Expected':<10} {'Actual':<10} {'Status':<10}")
print("-"*70)

all_correct = True
for player in players:
    name = player['Name']
    if name in key_players:
        expected = key_players[name]
        actual = player['Team']
        status = "✅ PASS" if actual == expected else "❌ FAIL"
        
        if actual != expected:
            all_correct = False
        
        print(f"{name:<25} {expected:<10} {actual:<10} {status:<10}")

print("="*70)
if all_correct:
    print("✅ ALL DASHBOARD TEAMS CORRECT!")
else:
    print("❌ SOME TEAMS INCORRECT IN DASHBOARD")
print("="*70)
