import re, json, os

desktop = r'C:\Users\JahnaviD\Desktop'
html_path = os.path.join(desktop, 'SPOJ_DSA_Viewer.html')

parts = [
    'SPOJ_DSA_Part27_Problems.json',
    'SPOJ_DSA_Part28_Problems.json',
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
        title_safe = p['title'][:60].replace('"', "'").replace('\\', '')
        code_safe = p['code'].replace('"', "'")
        entry = f'  {{s:{p["serial"]},code:"{code_safe}",title:"{title_safe}",topic:"{topic}",diff:"{diff}"}}'
        new_entries.append(entry)

print(f"New entries to add: {len(new_entries)}")

with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Find current count
match = re.search(r'(\d+) Problems', content)
old_count = int(match.group(1)) if match else 0
print(f"Current count in HTML: {old_count}")

# Insert before closing ];
insertion = '\n'.join(new_entries) + '\n'
content = content.replace('];', insertion + '];', 1)

# Update count
new_total = old_count + len(new_entries)
content = re.sub(r'\d+ Problems', f'{new_total} Problems', content)

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(content)

print(f"SUCCESS: HTML updated! {old_count} -> {new_total} (+{len(new_entries)} new problems)")
