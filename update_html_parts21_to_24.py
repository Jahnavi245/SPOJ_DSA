import re
import json
import os

desktop = r'C:\Users\JahnaviD\Desktop'
html_path = os.path.join(desktop, 'SPOJ_DSA_Viewer.html')

parts = [
    os.path.join(desktop, 'SPOJ_DSA_Part21_Problems.json'),
    os.path.join(desktop, 'SPOJ_DSA_Part22_Problems.json'),
    os.path.join(desktop, 'SPOJ_DSA_Part23_Problems.json'),
    os.path.join(desktop, 'SPOJ_DSA_Part24_Problems.json'),
]

new_entries = []
total_new = 0
for path in parts:
    if not os.path.exists(path):
        print(f"WARNING: {path} not found, skipping.")
        continue
    with open(path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    problems = data.get('problems', [])
    print(f"  {os.path.basename(path)}: {len(problems)} problems (serials {problems[0]['serial']}-{problems[-1]['serial']})")
    for p in problems:
        tags = p.get('tags', [])
        topic = tags[0] if tags else 'general'
        topic = topic.replace('"', '').replace("'", '')[:40]
        diff = p.get('independent_difficulty', 'Medium')
        title = p['title'][:60].replace('"', '').replace("'", '')
        entry = f'  {{s:{p["serial"]},code:"{p["code"]}",title:"{title}",topic:"{topic}",diff:"{diff}"}}'
        new_entries.append(entry)
        total_new += 1

print(f"\nTotal new problems to add: {total_new}")

with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Find the PROBLEMS array closing bracket
# The array ends with "];" - insert before that
insert_text = '\n'.join(new_entries) + '\n'

# Find last ]; in PROBLEMS array context
# We insert before the last ]; that closes the PROBLEMS array
idx = content.rfind('];')
if idx == -1:
    print("ERROR: Could not find ]; in HTML file!")
    exit(1)

content = content[:idx] + insert_text + content[idx:]

# Update total count in header
# Find pattern like "NNN Problems" in the header
match = re.search(r'(\d{3,4})\s*Problems', content)
if match:
    old_count = int(match.group(1))
    new_count = old_count + total_new
    content = content.replace(match.group(0), f'{new_count} Problems', 1)
    print(f"Updated problem count: {old_count} -> {new_count}")
else:
    print("WARNING: Could not find problem count in HTML, searching for other patterns...")
    # Try alternate patterns
    alt_match = re.search(r'Total.*?(\d+)', content[:2000])
    if alt_match:
        print(f"Found alternate count pattern: {alt_match.group(0)}")

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(content)

print(f"\nSUCCESS: HTML updated with {total_new} new problems!")
print(f"File saved: {html_path}")
