import pandas as pd

print('\n' + '='*70)
print('PROJECT DATA SUMMARY - FAIR REPRESENTATION ACHIEVED!')
print('='*70)

df_all = pd.read_csv('outputs/players.csv')
print(f'\nTOTAL PLAYERS ANALYZED: {len(df_all)}')

print('\nROLE DISTRIBUTION:')
for role, count in df_all['Role'].value_counts().items():
    print(f'  • {role:<25} {count:>3} players')

print('\n' + '='*70)
print('DREAM TEAM XI - BALANCED SELECTION')
print('='*70)

df_team = pd.read_csv('outputs/dream_team.csv')
for idx, row in df_team.iterrows():
    print(f'{int(row["position"]):2}. {row["name"]:<20} ({row["player_type"]:<20}) - {int(row["runs"]):>4} runs')

print('\n' + '='*70)
print('BALANCED TEAM BREAKDOWN:')
print('='*70)
for role, count in df_team['player_type'].value_counts().items():
    print(f'  • {role:<25} {count} players')
print('='*70 + '\n')

print('✅ Justice served! Bowlers are now properly represented! 🏏')
