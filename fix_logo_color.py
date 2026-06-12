import os
import re

proper_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="0" height="0" style="position:absolute;display:none">
  <defs>
    <filter id="logo-recolor" color-interpolation-filters="sRGB">
      <feColorMatrix type="matrix" values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 1 0"/>
      <feComponentTransfer>
        <feFuncR type="table" tableValues="0 0"/>
        <feFuncG type="table" tableValues="0 1"/>
        <feFuncB type="table" tableValues="0 0.615"/>
      </feComponentTransfer>
    </filter>
  </defs>
</svg>"""

# Find <svg ... > ... logo-recolor ... </svg>
pattern = re.compile(r'<svg[^>]*>\s*(?:<defs>\s*)?<filter id="logo-recolor".*?</svg>', re.IGNORECASE | re.DOTALL)

for file in os.listdir('.'):
    if file.endswith('.html'):
        with open(file, 'r', encoding='utf-8') as f:
            content = f.read()
            
        if 'logo-recolor' in content:
            new_content = pattern.sub(proper_svg, content)
            if new_content != content:
                with open(file, 'w', encoding='utf-8') as f:
                    f.write(new_content)
                print(f"Updated {file}")
