import csv
import json
from collections import defaultdict

rows = []
with open('ipl.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for r in reader:
        rows.append(r)

# ── 1. Player of the Match stats ──
potm_counts = defaultdict(int)
potm_toss_win = defaultdict(int)   # POTM when their team won toss
potm_toss_lose = defaultdict(int)  # POTM when their team lost toss
potm_teams = defaultdict(set)

for r in rows:
    p = r.get('player_of_match', '').strip()
    if not p or p == 'N':
        continue
    potm_counts[p] += 1
    tw = r.get('toss_winner', '').strip()
    w = r.get('winner', '').strip()
    
    # Figure out which team the POTM played for (they played for the winner)
    if w == tw:
        potm_toss_win[p] += 1
    else:
        potm_toss_lose[p] += 1
    if w:
        potm_teams[p].add(w)

# Top 30 players by POTM count
top_potm = sorted(potm_counts.items(), key=lambda x: -x[1])[:30]
potm_data = []
for name, count in top_potm:
    potm_data.append({
        'name': name,
        'count': count,
        'tossWin': potm_toss_win.get(name, 0),
        'tossLose': potm_toss_lose.get(name, 0),
        'teams': list(potm_teams.get(name, set()))
    })

# ── 2. Super Over records ──
super_overs = []
for r in rows:
    if r.get('super_over', '').strip() == 'Y':
        super_overs.append({
            'season': int(r['season']),
            'match': f"{r['team1']} vs {r['team2']}",
            'venue': r['venue'],
            'city': r.get('city', ''),
            'tossWinner': r['toss_winner'],
            'tossDecision': r['toss_decision'],
            'matchWinner': r.get('winner', '—'),
            'tossWinnerWonMatch': r.get('winner', '') == r.get('toss_winner', ''),
            'date': r.get('match_date', '')
        })

# ── 3. Season details (expanded) ──
season_details = defaultdict(lambda: {
    'matches': 0, 'fieldFirst': 0, 'batFirst': 0,
    'tossWinMatchWin': 0, 'tossTeams': defaultdict(int),
    'results': [], 'superOvers': 0,
    'avgMargin': [], 'biggestWin': None
})

for r in rows:
    s = int(r['season'])
    sd = season_details[s]
    sd['matches'] += 1
    dec = r.get('toss_decision', '').strip().lower()
    if dec == 'field':
        sd['fieldFirst'] += 1
    else:
        sd['batFirst'] += 1
    
    tw = r.get('toss_winner', '').strip()
    w = r.get('winner', '').strip()
    if tw == w and w:
        sd['tossWinMatchWin'] += 1
    
    sd['tossTeams'][tw] += 1
    
    if r.get('super_over', '').strip() == 'Y':
        sd['superOvers'] += 1
    
    margin = r.get('result_margin', '').strip()
    result_type = r.get('result', '').strip()
    if margin and margin != '':
        try:
            m = float(margin)
            sd['avgMargin'].append(m)
            if sd['biggestWin'] is None or m > sd['biggestWin']['margin']:
                sd['biggestWin'] = {
                    'match': f"{r['team1']} vs {r['team2']}",
                    'margin': m,
                    'type': result_type,
                    'winner': w
                }
        except ValueError:
            pass

season_json = {}
for s, sd in sorted(season_details.items()):
    top_toss = max(sd['tossTeams'].items(), key=lambda x: x[1]) if sd['tossTeams'] else ('—', 0)
    avg_m = round(sum(sd['avgMargin']) / len(sd['avgMargin']), 1) if sd['avgMargin'] else 0
    season_json[s] = {
        'matches': sd['matches'],
        'fieldFirst': sd['fieldFirst'],
        'batFirst': sd['batFirst'],
        'fieldPct': round(sd['fieldFirst'] / sd['matches'] * 100, 1) if sd['matches'] else 0,
        'tossWinMatchWin': sd['tossWinMatchWin'],
        'tossWinPct': round(sd['tossWinMatchWin'] / sd['matches'] * 100, 1) if sd['matches'] else 0,
        'topTossWinner': top_toss[0],
        'topTossWins': top_toss[1],
        'superOvers': sd['superOvers'],
        'avgMargin': avg_m,
        'biggestWin': sd['biggestWin']
    }

# ── 4. Prediction accuracy (retroactive) ──
# For each match, simulate what our model would have predicted
accuracy_records = []
for r in rows:
    tw = r.get('toss_winner', '').strip()
    w = r.get('winner', '').strip()
    if not w or w == '—':
        continue
    hit = tw == w
    accuracy_records.append({
        'season': int(r['season']),
        'hit': hit
    })

# Aggregate by season
acc_by_season = defaultdict(lambda: {'total': 0, 'hits': 0})
for rec in accuracy_records:
    acc_by_season[rec['season']]['total'] += 1
    if rec['hit']:
        acc_by_season[rec['season']]['hits'] += 1

accuracy_json = {}
for s, a in sorted(acc_by_season.items()):
    accuracy_json[s] = {
        'total': a['total'],
        'hits': a['hits'],
        'pct': round(a['hits'] / a['total'] * 100, 1) if a['total'] else 0
    }

# ── Output ──
output = {
    'potm': potm_data,
    'superOvers': super_overs,
    'seasonDetails': season_json,
    'accuracyBySeason': accuracy_json
}

print(json.dumps(output, indent=2, default=str))
