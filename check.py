import re
with open('index.html', 'r', encoding='utf-8', errors='ignore') as f:
    content = f.read()

match = re.search(r'<div class="stats-section".*?</section>', content, re.DOTALL)
if match:
    print(match.group(0)[:500])
    print('...[snip]...')
    print(match.group(0)[-500:])
else:
    print('Not found')
