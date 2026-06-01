import re
import json
import os

desktop = r'C:\Users\JahnaviD\Desktop'
html_path = os.path.join(desktop, 'SPOJ_DSA_Viewer.html')

parts_to_add = [
    'SPOJ_DSA_Part25_Problems.json',
    'SPOJ_DSA_Part26_Problems.json',
]

new_entries = []
total_added = 0

for fname in parts_to_add:
    fpath = os.path.join(desktop, fname)
    with open(fpath, 'r', encoding='utf-8') as f:
        data = json.load(f)
    for p in data['problems']:
        tags = p.get('tags', [])
        topic = tags[0] if tags else 'general'
        diff = p.get('independent_difficulty', 'Medium')
        title_safe = p['title'][:60].replace('"', "'").replace('\\', '')
        entry = f'  {{s:{p["serial"]},code:"{p["code"]}",title:"{title_safe}",topic:"{topic}",diff:"{diff}"}}'
        new_entries.append(entry)
        total_added += 1

print(f"Problems to add: {total_added}")

with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Find current count
m = re.search(r'(\d+) Problems', content)
current_total = int(m.group(1)) if m else 0
new_total = current_total + total_added
print(f"Current total: {current_total} -> New total: {new_total}")

# Insert before the first ]; (closing the PROBLEMS array)
insert_text = '\n'.join(new_entries) + '\n'
content = content.replace('];', insert_text + '];', 1)

# Update the count header
content = re.sub(r'\d+ Problems', f'{new_total} Problems', content)

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(content)

print(f"SUCCESS: HTML updated with {total_added} new problems! Total now: {new_total}")
