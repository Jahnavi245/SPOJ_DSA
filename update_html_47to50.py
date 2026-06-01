import re, json, os

desktop = r'C:\Users\JahnaviD\Desktop'
html_path = os.path.join(desktop, 'SPOJ_DSA_Viewer.html')
parts = [
    'SPOJ_DSA_Part47_Problems.json',
    'SPOJ_DSA_Part48_Problems.json',
    'SPOJ_DSA_Part49_Problems.json',
    'SPOJ_DSA_Part50_Problems.json'
]

new_entries = []
for fname in parts:
    fpath = os.path.join(desktop, fname)
    if not os.path.exists(fpath):
        print(f'MISSING: {fname}')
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

print(f'Collected {len(new_entries)} new entries')

with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

old_len = len(content)
insert_str = ',\n' + ',\n'.join(new_entries) + '\n'
content = content.replace('];', insert_str + '];', 1)

NEW_TOTAL = 2255
content = re.sub(r'\d{3,5} Problems', f'{NEW_TOTAL} Problems', content)

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(content)

print(f'Done: HTML updated ({old_len} -> {len(content)} bytes), {NEW_TOTAL} Problems')
