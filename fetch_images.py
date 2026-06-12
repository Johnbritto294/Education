import urllib.request
import os

urls = [
    ("images/course_dev.webp", "https://images.unsplash.com/photo-1498050108023-c5249f4df085?auto=format&fit=crop&w=500&q=60&fm=webp"),
    ("images/course_design.webp", "https://images.unsplash.com/photo-1561070791-2526d30994b5?auto=format&fit=crop&w=500&q=60&fm=webp"),
    ("images/course_finance.webp", "https://images.unsplash.com/photo-1460925895917-afdab827c52f?auto=format&fit=crop&w=500&q=60&fm=webp"),
    ("images/course_ai.webp", "https://images.unsplash.com/photo-1555949963-aa79dcee981c?auto=format&fit=crop&w=500&q=60&fm=webp"),
    ("images/course_marketing.webp", "https://images.unsplash.com/photo-1533750516457-a7f992034fec?auto=format&fit=crop&w=500&q=60&fm=webp"),
    ("images/course_management.webp", "https://images.unsplash.com/photo-1507679799987-c73779587ccf?auto=format&fit=crop&w=500&q=60&fm=webp")
]

os.makedirs("images", exist_ok=True)

for filename, url in urls:
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req) as response, open(filename, 'wb') as out_file:
        data = response.read()
        out_file.write(data)
        print(f"Saved {filename}, size: {len(data)/1024:.1f} KB")
