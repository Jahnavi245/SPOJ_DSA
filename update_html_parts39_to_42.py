import re, json, os

desktop = r'C:\Users\JahnaviD\Desktop'
html_path = os.path.join(desktop, 'SPOJ_DSA_Viewer.html')
parts = [
    'SPOJ_DSA_Part39_Problems.json',
    'SPOJ_DSA_Part40_Problems.json',
    'SPOJ_DSA_Part41_Problems.json',
    'SPOJ_DSA_Part42_Problems.json',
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
        entry = (
            f'  {{s:{p["serial"]},code:"{p["code"]}",'
            f'title:"{title}",topic:"{topic}",diff:"{diff}"}}'
        )
        new_entries.append(entry)

with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Append new entries before the closing ];
content = content.replace('];', '\n'.join(new_entries) + '\n];', 1)

# Update the total count label
NEW_TOTAL = 1895
content = re.sub(r'\d{3,5} Problems', f'{NEW_TOTAL} Problems', content)

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(content)

print(f'Done: HTML updated to {NEW_TOTAL} problems')
print(f'New entries added: {len(new_entries)}')
