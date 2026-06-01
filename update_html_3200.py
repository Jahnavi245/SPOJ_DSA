import re, json, os

desktop = r'C:\Users\JahnaviD\Desktop'
html_path = os.path.join(desktop, 'SPOJ_DSA_Viewer.html')

parts = [
    'SPOJ_DSA_Part68_Problems.json',
    'SPOJ_DSA_Part69_Problems.json',
    'SPOJ_DSA_Part70_Problems.json',
    'SPOJ_DSA_Part71_Problems.json',
]

new_entries = []
for fname in parts:
    fpath = os.path.join(desktop, fname)
    with open(fpath, 'r', encoding='utf-8') as f:
        data = json.load(f)
    for p in data['problems']:
        tags = p.get('tags', [])
        topic = tags[0] if tags else 'general'
        diff = p.get('independent_difficulty', 'Medium')
        title = p['title'][:60].replace('"', "'").replace('\\', '')
        entry = '  {s:' + str(p['serial']) + ',code:"' + p['code'] + '",title:"' + title + '",topic:"' + topic + '",diff:"' + diff + '"}'
        new_entries.append(entry)

CURRENT_TOTAL = 3020
NEW_TOTAL = CURRENT_TOTAL + len(new_entries)

print(f"Loaded {len(new_entries)} new entries. New total = {NEW_TOTAL}")

with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Insert before the closing ];
insert_block = ',\n' + ',\n'.join(new_entries) + '\n'
content = content.replace('];', insert_block + '];', 1)

# Update problem count display
content = re.sub(r'\d{3,5} Problems', f'{NEW_TOTAL} Problems', content)

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(content)

print(f'Done: HTML updated to {NEW_TOTAL} problems')
