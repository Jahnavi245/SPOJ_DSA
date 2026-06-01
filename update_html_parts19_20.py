import re, json

html_path = r'C:\Users\JahnaviD\Desktop\SPOJ_DSA_Viewer.html'
part19_path = r'C:\Users\JahnaviD\Desktop\SPOJ_DSA_Part19_Problems.json'
part20_path = r'C:\Users\JahnaviD\Desktop\SPOJ_DSA_Part20_Problems.json'

with open(html_path, 'r', encoding='utf-8') as f:
    html = f.read()

def difficulty_tag(d):
    if d == 'Easy': return 'Easy'
    if d == 'Medium': return 'Medium'
    if d == 'Hard': return 'Hard'
    return d

new_entries = []
for path in [part19_path, part20_path]:
    with open(path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    for p in data['problems']:
        topic = p.get('tags', [''])[0] if p.get('tags') else ''
        diff = p.get('independent_difficulty', 'Medium')
        code = p.get('code', '')
        title = p.get('title', '')
        link = p.get('link', '')
        s = p.get('serial', 0)
        entry = '  {s:%d, code:"%s", title:"%s", topic:"%s", diff:"%s", link:"%s"}' % (
            s, code.replace('"','\\"'), title.replace('"','\\"'), topic.replace('"','\\"'), diff, link.replace('"','\\"'))
        new_entries.append(entry)

insert_text = ',\n'.join(new_entries) + '\n'

# Find insertion point before closing ];
html_new = re.sub(r'(\s*\];\s*//\s*END PROBLEMS)', ',\n' + insert_text + r'\1', html, count=1)

if html_new == html:
    # Try alternate closing pattern
    html_new = html.replace('\n];', ',\n' + insert_text + '\n];', 1)

if html_new == html:
    print("ERROR: Could not find insertion point. Trying regex fallback...")
    # Find last }  followed by ]; 
    html_new = re.sub(r'(\s*\}\s*\n\s*\];)', ',\n' + insert_text + '\n];', html, count=1)

# Update counts in title/badges
old_count_match = re.search(r'(\d+)\s*Problems', html_new[:2000])
if old_count_match:
    old_count = int(old_count_match.group(1))
    new_count = old_count + 90
    html_new = html_new.replace(str(old_count) + ' Problems', str(new_count) + ' Problems', 1)
    print(f"Updated count: {old_count} -> {new_count}")

# Also update any "X problems" badge text near the top
html_new = re.sub(r'(\d+) problems', lambda m: str(int(m.group(1))+90) + ' problems' if int(m.group(1)) == 815 else m.group(0), html_new)

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(html_new)

print("SUCCESS: Updated HTML with Part 19 (816-860) and Part 20 (861-905)")
print(f"Total new entries added: {len(new_entries)}")
