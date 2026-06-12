import os
import re

new_script = """document.querySelectorAll('.nav-logo').forEach(logo=>{
  logo.addEventListener('click',function(e){
    e.preventDefault();
    const loader=document.createElement('div');
    loader.id='loader';
    loader.style.cssText='position:fixed;inset:0;background:#121212;z-index:99997;display:flex;align-items:center;justify-content:center;flex-direction:column;gap:20px;transition:opacity .6s,visibility .6s';
    loader.innerHTML='<div style="display:flex;align-items:center;gap:15px;height:64px"><img src="logo.png" alt="Logo" style="height:64px;width:auto;filter:drop-shadow(0 4px 20px rgba(0,255,157,.3))"/><svg viewBox="0 0 24 24" fill="#00FF9D" width="48" height="48" style="filter:drop-shadow(0 4px 20px rgba(0,255,157,.3))"><path d="M12 3L1 9L12 15L21 10.09V17H23V9M5 13.18V17.18L12 21L19 17.18V13.18L12 17L5 13.18Z"/></svg></div><div style="width:220px;height:3px;background:rgba(255,255,255,.1);border-radius:99px;overflow:hidden"><div style="height:100%;background:linear-gradient(90deg,#00FF9D,#00CC7D);border-radius:99px;width:0;animation:loadProgress .8s ease forwards"></div></div><div style="color:rgba(255,255,255,.4);font-size:.8rem;letter-spacing:.2em;text-transform:uppercase">Loading...</div><style>@keyframes loadProgress{0%{width:0}100%{width:100%}}</style>';
    document.body.appendChild(loader);
    setTimeout(()=>{
      let hrefAttr = this.getAttribute('href');
      if (!hrefAttr || hrefAttr === '#' || this.href === window.location.href) {
        window.location.reload();
      } else {
        window.location.href = this.href;
      }
    },800);
  });
"""

pattern = re.compile(r"document\.querySelectorAll\('\.nav-logo'\)\.forEach.*?\}\);", re.DOTALL)

for file in os.listdir('.'):
    if file.endswith('.html'):
        with open(file, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
        
        if "document.querySelectorAll('.nav-logo')" in content:
            new_content = pattern.sub(new_script.replace('\\', '\\\\'), content, count=1)
            if new_content != content:
                with open(file, 'w', encoding='utf-8') as f:
                    f.write(new_content)
                print(f"Updated {file}")
