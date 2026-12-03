from pathlib import Path
import re
p = Path('src/index.html')
s = p.read_text(encoding='utf-8')
s = re.sub(r'<div class="scene".*?<p class="location"', '<figure class="portrait"><img src="assets/arsen.webp" width="768" height="1024" alt="Arsen Karamurzanov" fetchpriority="high"></figure><p class="location"', s)
s = s.replace('<p class="eyebrow">LET’S TALK</p>', '')
p.write_text(s, encoding='utf-8')
p = Path('src/styles.css')
s = p.read_text(encoding='utf-8')
# Remove unused illustration CSS, retain the surrounding responsive design.
s = re.sub(r'\.scene\{.*?(?=\.study-grid)', '', s)
s = s.replace('.scene{height:300px;max-width:480px;width:100%;justify-self:center}', '')
s += '\n.portrait{margin:0;max-width:420px;justify-self:center;width:100%;transform:rotate(2deg);padding:10px;background:#302538;border:1px solid var(--line);border-radius:90px 90px 12px 12px;box-shadow:0 20px 60px #0004}.portrait img{display:block;width:100%;height:auto;border-radius:80px 80px 6px 6px}@media(max-width:800px){.portrait{max-width:320px;transform:none}}\n'
p.write_text(s, encoding='utf-8')
