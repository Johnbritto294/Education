import os
import re

replacements = [
    (r'src="images/1423666639041-f56000c27a9a\.webp"?', 'src="images/course_dev.webp"'),
    (r'src="images/1434030216411-0b793f4b4173\.webp"?', 'src="images/course_design.webp"'),
    (r'src="images/1488190211105-8b0e65b80b4e\.webp"?', 'src="images/course_finance.webp"'),
    (r'src="images/1503676260728-1c00da094a0b\.webp"?', 'src="images/course_ai.webp"'),
    (r'src="images/1513258496099-48168024aec0\.webp"?', 'src="images/course_marketing.webp"'),
    (r'src="images/1517048679934\.webp"?', 'src="images/course_management.webp"'),
]

for filename in ['index.html', 'courses.html']:
    if not os.path.exists(filename):
        continue
    with open(filename, 'r', encoding='utf-8') as f:
        content = f.read()
    
    new_content = content
    for pattern, repl in replacements:
        new_content = re.sub(pattern, repl, new_content)
    
    if new_content != content:
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Updated {filename}")
