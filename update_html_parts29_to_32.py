import re, json, os

desktop = r'C:\Users\JahnaviD\Desktop'
html_path = os.path.join(desktop, 'SPOJ_DSA_Viewer.html')

parts = [
    'SPOJ_DSA_Part29_Problems.json',
    'SPOJ_DSA_Part30_Problems.json',
    'SPOJ_DSA_Part31_Problems.json',
    'SPOJ_DSA_Part32_Problems.json',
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
        title = p['title'][:60].replace('"', "'")
        entry = f'  {{s:{p["serial"]},code:"{p["code"]}",title:"{title}",topic:"{topic}",diff:"{diff}"}}'
        new_entries.append(entry)

print(f"Loaded {len(new_entries)} new problems")

with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

insert_text = '\n'.join(new_entries) + '\n'
content = content.replace('];', insert_text + '];', 1)

NEW_TOTAL = 1445
content = re.sub(r'\d{3,4} Problems', f'{NEW_TOTAL} Problems', content)

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(content)

print(f"Done: HTML updated to {NEW_TOTAL} problems")
