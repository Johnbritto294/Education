import re

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

def replace_thumb(content, stagger_num, new_img_src):
    pattern = rf'(<div class="course-card reveal stagger-{stagger_num}">\s*<div class="course-thumb">)\s*(?:<div class="course-thumb-bg"[^>]*>\s*</div>|<img[^>]*>)'
    repl = rf'\1\n          <img src="images/{new_img_src}" alt="Course" loading="lazy" style="width:100%;height:100%;object-fit:cover"/>'
    return re.sub(pattern, repl, content, count=1)

content = replace_thumb(content, 1, 'course_dev.webp')
content = replace_thumb(content, 2, 'course_design.webp')
content = replace_thumb(content, 3, 'course_finance.webp')
content = replace_thumb(content, 4, 'course_ai.webp')
content = replace_thumb(content, 5, 'course_marketing.webp')
content = replace_thumb(content, 6, 'course_management.webp')

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)
print("Updated index.html thumbnails")
