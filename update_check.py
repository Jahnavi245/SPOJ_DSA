import re, json, os

desktop = r'C:\Users\JahnaviD\Desktop'
html_path = os.path.join(desktop, 'SPOJ_DSA_Viewer.html')
parts = ['SPOJ_DSA_Part43_Problems.json', 'SPOJ_DSA_Part44_Problems.json',
         'SPOJ_DSA_Part45_Problems.json', 'SPOJ_DSA_Part46_Problems.json']

new_entries = []
for fname in parts:
    with open(os.path.join(desktop, fname), 'r', encoding='utf-8') as f:
        data = json.load(f)
    for p in data['problems']:
        tags = p.get('tags', [])
        topic = tags[0] if tags else 'general'
        diff = p.get('independent_difficulty', 'Medium')
        title = p['title'][:60].replace('"', "'").replace('\\', '')
        entry = '  {s:' + str(p['serial']) + ',code:"' + p['code'] + '",title:"' + title + '",topic:"' + topic + '",diff:"' + diff + '"}'
        new_entries.append(entry)

print(f'New entries to add: {len(new_entries)}')

with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

idx = content.rfind('];')
print(f'Found ]; at index: {idx}')
print(f'Context: ...{repr(content[idx-80:idx+5])}')
