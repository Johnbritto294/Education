import re
with open('index.html', 'r', encoding='utf-8', errors='ignore') as f:
    content = f.read()

pattern = r'<div class="stats-section" id="about">.*?</section>'
match = re.search(pattern, content, re.DOTALL)
if match:
    print(len(match.group(0)))
else:
    print('Not found')
