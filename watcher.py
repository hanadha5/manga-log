import json

with open('data.json', 'r', encoding='utf-8') as f:
    db = json.load(f)

new_drops = [s for s in db['series'] if s['latest_ch'] > s['last_notified_ch']]
if not new_drops:
    print('No new chapters. Exiting silently (0 commits).')
else:
    for s in new_drops:
        s['last_notified_ch'] = s['latest_ch']
    with open('data.json', 'w', encoding='utf-8') as f:
        json.dump(db, f, indent=2)
    print(f'Updated {len(new_drops)} series!')
