import re, json, os

desktop = r'C:\Users\JahnaviD\Desktop'
html_path = os.path.join(desktop, 'SPOJ_DSA_Viewer.html')

parts = [
    'SPOJ_DSA_Part59_Problems.json',
    'SPOJ_DSA_Part60_Problems.json',
    'SPOJ_DSA_Part61_Problems.json',
    'SPOJ_DSA_Part62_Problems.json',
    'SPOJ_DSA_Part63_Problems.json',
]

new_entries = []
loaded = 0
for fname in parts:
    fpath = os.path.join(desktop, fname)
    if not os.path.exists(fpath):
        print(f'WARNING: {fname} not found, skipping')
        continue
    with open(fpath, 'r', encoding='utf-8') as f:
        data = json.load(f)
    for p in data['problems']:
        tags = p.get('tags', [])
        topic = tags[0] if tags else 'general'
        diff = p.get('independent_difficulty', 'Medium')
        title = p['title'][:60].replace('"', "'").replace('\\', '')
        entry = '  {s:' + str(p['serial']) + ',code:"' + p['code'] + '",title:"' + title + '",topic:"' + topic + '",diff:"' + diff + '"}'
        new_entries.append(entry)
        loaded += 1
    print(f'Loaded {len(data["problems"])} entries from {fname}')

print(f'Total new entries: {loaded}')

with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

NEW_TOTAL = 2615 + loaded
insert_str = ',\n' + ',\n'.join(new_entries) + '\n'
content = content.replace('];', insert_str + '];', 1)
content = re.sub(r'\d{3,5} Problems', f'{NEW_TOTAL} Problems', content)

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(content)

print(f'Done: HTML updated to {NEW_TOTAL} problems')
