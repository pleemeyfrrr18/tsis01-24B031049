"""One-time source migration for reviewed fallback and translated decoration."""
from pathlib import Path
p = Path('src/index.html')
s = p.read_text(encoding='utf-8')
s = s.replace('<button data-testid=', '<button disabled data-testid=')
s = s.replace('<main id="main">', '<main id="main" tabindex="-1">\n<noscript><p>Для переключения языков включите JavaScript. Enable JavaScript to switch languages. Тілді ауыстыру үшін JavaScript қосыңыз.</p></noscript>')
s = s.replace('class="project-art violet" aria-hidden="true">notes / summary / practice', 'class="project-art violet" aria-hidden="true" data-text="projectArtStudy">конспекты / резюме / практика')
s = s.replace('class="project-art amber" aria-hidden="true">inbox / sort / focus', 'class="project-art amber" aria-hidden="true" data-text="projectArtMail">письма / порядок / фокус')
p.write_text(s, encoding='utf-8')
