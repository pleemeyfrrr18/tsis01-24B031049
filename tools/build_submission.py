"""Build the course PDF/PPTX package from repository sources.

Requires reportlab, python-pptx and Pillow. Run from the repository root.
Render diagrams/*.puml with PlantUML first. Font defaults target Windows Arial.
"""
from pathlib import Path
import csv
import html
import json
import re
from PIL import Image as PILImage
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph,
    Spacer, PageBreak, NextPageTemplate, Image, Table, TableStyle, KeepTogether)
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'submission'
FIG = ROOT/'docs/diagrams'
QA = ROOT/'docs/evidence/package-preview'
OUT.mkdir(exist_ok=True); QA.mkdir(parents=True, exist_ok=True)
META = json.loads((ROOT/'submission.json').read_text(encoding='utf-8'))
PURPLE = colors.HexColor('#594073')
INK = colors.HexColor('#252132')
MUTED = colors.HexColor('#645D70')
for name,file in [('Arial','arial.ttf'),('Arial-Bold','arialbd.ttf'),('Arial-Italic','ariali.ttf')]:
    pdfmetrics.registerFont(TTFont(name,str(Path('C:/Windows/Fonts')/file)))
pdfmetrics.registerFontFamily('Arial',normal='Arial',bold='Arial-Bold',italic='Arial-Italic',boldItalic='Arial-Bold')
STYLE={
 'body':ParagraphStyle('body',fontName='Arial',fontSize=10,leading=13.5,textColor=INK,spaceAfter=5,splitLongWords=True),
 'small':ParagraphStyle('small',fontName='Arial',fontSize=8.5,leading=11,textColor=INK,spaceAfter=4,splitLongWords=True),
 'h1':ParagraphStyle('h1',fontName='Arial-Bold',fontSize=21,leading=26,textColor=PURPLE,spaceAfter=16,keepWithNext=True),
 'h2':ParagraphStyle('h2',fontName='Arial-Bold',fontSize=13,leading=17,textColor=PURPLE,spaceBefore=12,spaceAfter=8,keepWithNext=True),
 'h3':ParagraphStyle('h3',fontName='Arial-Bold',fontSize=11,leading=15,textColor=INK,spaceBefore=8,spaceAfter=6,keepWithNext=True),
 'cover':ParagraphStyle('cover',fontName='Arial-Bold',fontSize=32,leading=38,textColor=PURPLE,spaceAfter=20),
}

def txt(path):return (ROOT/path).read_text(encoding='utf-8')
def esc(value):return html.escape(str(value),quote=False)
def rich(value):
    value=esc(value)
    value=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',lambda m:m[1]+' ('+m[2]+')',value)
    value=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',value)
    value=re.sub(r'`([^`]+)`',r'<font color="#594073">\1</font>',value)
    return value
def para(value,style='body'):return Paragraph(rich(value),STYLE[style])
def table(rows,widths=None):
    content=[[para(cell,'small') for cell in row] for row in rows]
    t=Table(content,colWidths=widths,repeatRows=1,hAlign='LEFT')
    t.setStyle(TableStyle([
      ('BACKGROUND',(0,0),(-1,0),colors.HexColor('#E8E0F0')),
      ('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),6),
      ('RIGHTPADDING',(0,0),(-1,-1),6),('TOPPADDING',(0,0),(-1,-1),6),
      ('BOTTOMPADDING',(0,0),(-1,-1),6),
      ('LINEBELOW',(0,0),(-1,0),.6,PURPLE),
      ('LINEBELOW',(0,1),(-1,-1),.25,colors.HexColor('#DDD8E2')),
      ('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,colors.HexColor('#FAF8FC')])]))
    return t

def markdown(source):
    lines=source.splitlines(); story=[]; i=0; code=False
    if lines and lines[0]=='---':
        end=lines.index('---',1)
        story.append(para(' | '.join(lines[1:end]),'small'));i=end+1
    while i<len(lines):
        line=lines[i].strip();i+=1
        if not line:continue
        if line.startswith('```'):code=not code;continue
        if code:
            story.append(para(line,'small'));continue
        if line.startswith('|'):
            raw=[line]
            while i<len(lines) and lines[i].strip().startswith('|'):
                raw.append(lines[i].strip());i+=1
            rows=[]
            for row in raw:
                cells=[c.strip() for c in row.strip('|').split('|')]
                if all(re.fullmatch(r'[:\- ]+',c) for c in cells):continue
                rows.append(cells)
            n=len(rows[0]);widths=[499/n]*n
            if n==5:widths=[33,132,57,155,122]
            story.extend([table(rows,widths),Spacer(1,10)]);continue
        if line.startswith('#'):
            level=len(line)-len(line.lstrip('#'))
            story.append(para(line.lstrip('#').strip(),'h1' if level==1 else 'h2' if level==2 else 'h3'));continue
        story.append(para(line))
    return story

def footer(canvas,doc):
    w,h=canvas._pagesize
    canvas.saveState();canvas.setStrokeColor(colors.HexColor('#DDD8E2'));canvas.line(48,38,w-48,38)
    canvas.setFont('Arial',8);canvas.setFillColor(MUTED)
    canvas.drawString(48,25,'TSIS #01 | Arsen Karamurzanov | 24B031049')
    canvas.drawRightString(w-48,25,str(doc.page));canvas.restoreState()

def pdf(name,story,title):
    doc=BaseDocTemplate(str(OUT/name),pagesize=A4,title=title,author=META['full_name'],leftMargin=48,rightMargin=48,topMargin=48,bottomMargin=50)
    frames=[]
    for label,size in [('portrait',A4),('landscape',landscape(A4))]:
        w,h=size
        frames.append(PageTemplate(id=label,frames=[Frame(48,50,w-96,h-98,leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)],onPage=footer,pagesize=size))
    doc.addPageTemplates(frames);doc.build(story)

def cover(title,subtitle):
    return [Spacer(1,65),para('SOFTWARE ENGINEERING / TSIS #01','h2'),para(title,'cover'),para(subtitle),Spacer(1,20),
      para('Arsen Karamurzanov','h2'),para('24B031049 | Tue, 16 - 19'),para('Computer Engineering and Software | KBTU'),
      para('Prepared: 6 December 2026'),Spacer(1,25),para(META['site_url']),para(META['repo_url']),PageBreak()]

def figure(story,name,title,caption,wide=False):
    story.extend([NextPageTemplate('landscape' if wide else 'portrait'),PageBreak()])
    story.append(para(title,'h1'))
    image=Image(str(FIG/name))
    maxw,maxh=(745,415) if wide else (499,610)
    scale=min(maxw/image.imageWidth,maxh/image.imageHeight)
    image.drawWidth=image.imageWidth*scale;image.drawHeight=image.imageHeight*scale
    story.extend([image,Spacer(1,10),para(caption,'small')])

def rows(path):
    with (ROOT/path).open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f))

def build_report():
    story=cover('Personal Portfolio','Engineering report: requirements, design, implementation, verification and launch.')
    story+=markdown('''# Report overview
This individual project is a buildless, trilingual portfolio. It presents education, subjects, hobbies, student projects, plans, contact details and privacy information. The site uses semantic HTML, CSS and JavaScript; InfinityFree serves the public HTTPS version.
## Reading guide
1. Requirements and iterative plan
2. Content, privacy and sources
3. Architecture, UML and wireframes
4. Implementation and AI-assisted workflow
5. Traceability and executed tests
6. Deployment and screenshots
7. Reflection and release checklist
Evidence distinguishes automated checks from participant-reported results. No final release tag is asserted by this report. Exact deployed commit remains unconfirmed; see the release checklist.
''')
    story.append(PageBreak());story+=markdown(txt('docs/01_requirements.md'))
    req=rows('docs/requirements.csv')
    for kind,title in [('FR','Functional requirements'),('NFR','Non-functional requirements')]:
        story.extend([para(title,'h2'),table([['ID','Requirement','Priority / iteration']]+[[r['id'],r['text'],r['priority']+' / '+r['iteration']] for r in req if r['type']==kind],[53,362,84])])
    story.append(PageBreak());story.append(para('User stories and acceptance criteria','h1'))
    for storyrow in [r for r in req if r['type']=='US']:
        story.append(para(storyrow['id']+' / '+storyrow['parent'],'h2'));story.append(para(storyrow['text']))
        for ac in [r for r in req if r['parent']==storyrow['id']]:story.append(para(ac['id']+': '+ac['text']))
    story.append(PageBreak());story+=markdown(txt('docs/02_content_privacy.md'));story+=markdown(txt('LICENSES.md'))
    story.append(PageBreak());story+=markdown(txt('docs/03_design.md'))
    figure(story,'components.png','UML component diagram','Editable source: docs/diagrams/components.puml. Arrows describe file dependencies and browser interactions.',True)
    figure(story,'sequence.png','UML sequence diagram','Editable source: docs/diagrams/sequence.puml. The storage exception branch preserves the rendered language.')
    figure(story,'sitemap.png','Sitemap','Eight required sections on one page; all three languages share the same structure.')
    figure(story,'wireframes.png','Desktop and mobile wireframes','Editable source: docs/diagrams/wireframes.svg. Planning wireframes are intentionally low fidelity; the portrait replaced the original illustration during iteration 2.',True)
    story.extend([NextPageTemplate('portrait'),PageBreak()])
    story+=markdown('''# Implementation and AI workflow
The website has no build step, external runtime package, backend or authentication. The translation dictionaries remain separate from HTML/CSS. render delegates to focused helpers for metadata, text, lists, projects, navigation, controls and guarded localStorage writes. Text is inserted with textContent rather than interpreting it as HTML.
Language buttons have the required test IDs. Sections have data-section markers. Language changes update html lang, title, description and accessible labels. Native links, a skip link and visible focus styles support keyboard navigation. Responsive layouts were tested at 375, 768 and 1440 pixels. With JavaScript disabled, Russian fallback content remains readable and language buttons are disabled.
Codex generated the design and code from the student's requirements and personal content. The student supplied feedback, reported display issues and managed hosting. Six lifecycle exchanges are preserved in ai/; 03_AI_Evidence.pdf contains English records and verbatim originals. Model names are not guessed.
''')
    story+=markdown(txt('docs/05_ai_review.md'))
    story.append(PageBreak());story+=markdown(txt('docs/04_testing.md'))
    tests=rows('docs/tests.csv')
    story.append(para('Acceptance criterion traceability','h2'))
    trace=[['AC','Parent story','Tests','Recorded outcomes']]
    for ac in [r for r in req if r['type']=='AC']:
        linked=[t for t in tests if t['ac_id']==ac['id']]
        trace.append([ac['id'],ac['parent'],', '.join(t['test_id'] for t in linked),', '.join(sorted(set(t['result'] for t in linked)))])
    story.append(table(trace,[52,74,243,130]))
    story.append(para('T-* are automated runs; M-* are participant reports. PASS does not imply independent proof of translation quality or universal usability.','small'))
    story.append(PageBreak());story.append(para('Executed test register','h1'))
    for t in tests:
        story.append(para(f"{t['test_id']} / {t['category']} / {t['result']}",'h2'))
        story.append(para(f"Criterion: {t['ac_id'] or 'additional quality check'} | Date: {t['date']}",'small'))
        for key in ['steps','expected','actual','evidence']:
            story.append(para(key.capitalize()+': '+t[key]))
        if t['fix']:story.append(para('Fix: '+t['fix']))
    story.append(PageBreak());story+=markdown(txt('docs/evidence/manual-session-2026-12-04.md'))
    story.append(PageBreak());story+=markdown(txt('docs/06_deployment.md'))
    for name,title in [('hosted-desktop-hero.png','Published desktop view'),('hosted-mobile-hero.png','Published mobile view')]:
        story.append(PageBreak());story.append(para(title,'h1'))
        im=Image(str(QA/name));factor=min(499/im.imageWidth,610/im.imageHeight);im.drawWidth=im.imageWidth*factor;im.drawHeight=im.imageHeight*factor
        story.extend([im,Spacer(1,10),para('Cropped for readability from the retained hosted screenshot. Full source evidence: docs/evidence/hosted/. These images are historical deployment evidence, not proof of a particular final commit.','small')])
    story.append(PageBreak());story+=markdown(txt('docs/07_reflection.md'))
    story.append(PageBreak());story+=markdown(txt('docs/submission-status.md'))
    pdf('01_Report.pdf',story,'TSIS 01 — Engineering Report')

def build_ai():
    story=cover('AI Workflow Evidence','Six real lifecycle interactions, evaluation and original-language evidence.')
    story+=markdown(txt('ai/README.md'))
    story.append(para('Historical records','h2'))
    story.append(para('Statements about pending work inside quoted responses describe their original dates. Later completion does not change those exact responses. English translations are labeled and must be read together with the original appendix.'))
    for i in range(1,7):
        story.append(PageBreak());story.append(para(f'Exchange {i:02}','h1'));story+=markdown(txt(f'ai/exchange-{i:02}.md'))
    story.append(PageBreak());story.append(para('Appendix: verbatim originals','h1'))
    story.append(para('The original Russian prompts and final answers are retained to satisfy exact-evidence requirements. Main documentation is English. IDE/environment wrappers are excluded. This appendix is not a full export of intermediate tool execution.'))
    for i in range(1,7):
        source=txt(f'ai/originals/exchange-{i:02}.md')
        prompt=source.split('## Exact prompt',1)[1].split('\n## ',1)[0].strip()
        response=source.split('## Complete response',1)[1].split('\n## Output used',1)[0].strip()
        story.append(PageBreak());story.append(para(f'Original exchange {i:02}','h1'))
        story.append(para('Exact prompt','h2'));story+=markdown(prompt)
        story.append(para('Complete final response','h2'));story+=markdown(response)
    pdf('03_AI_Evidence.pdf',story,'TSIS 01 — AI Evidence')

def build_slides():
    deck=Presentation();deck.slide_width=Inches(13.333);deck.slide_height=Inches(7.5)
    dark=RGBColor.from_string('17141F');white=RGBColor.from_string('F4EDF6');accent=RGBColor.from_string('C8ABF4');muted=RGBColor.from_string('C0B3C9')
    def text(slide,x,y,w,h,value,size=24,color=white,bold=False):
        box=slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
        tf=box.text_frame;tf.word_wrap=True;tf.margin_left=0;tf.margin_right=0
        for n,line in enumerate(value.split('\n')):
            p=tf.paragraphs[0] if n==0 else tf.add_paragraph();p.text=line;p.font.name='Arial';p.font.size=Pt(size);p.font.bold=bold;p.font.color.rgb=color;p.space_after=Pt(14)
        return box
    def slide(title,subtitle=''):
        s=deck.slides.add_slide(deck.slide_layouts[6]);s.background.fill.solid();s.background.fill.fore_color.rgb=dark
        text(s,.6,.3,12,.35,'TSIS #01 / SOFTWARE ENGINEERING',12,accent)
        text(s,.6,.9,12,1,title,32,white,True)
        if subtitle:text(s,.6,1.9,12,.65,subtitle,18,muted)
        text(s,.6,7.05,11,.25,'Arsen Karamurzanov | 24B031049 | 6 December 2026',11,muted)
        text(s,12.2,7.05,.5,.25,str(len(deck.slides)),11,muted)
        return s
    def image(s,path,x,y,w,h):
        with PILImage.open(path) as im:iw,ih=im.size
        factor=min(w/iw,h/ih);dw,dh=iw*factor,ih*factor
        s.shapes.add_picture(str(path), Inches(x+(w-dw)/2), Inches(y+(h-dh)/2),width=Inches(dw),height=Inches(dh))
    s=slide('Personal portfolio','A small website with a traceable engineering process')
    text(s,.7,2.9,6,3,'Kazakh / Russian / English\nHTML + CSS + JavaScript\nInfinityFree HTTPS hosting',25)
    image(s,QA/'hosted-desktop-hero.png',7,2.65,5.6,3.8)
    s.notes_slide.notes_text_frame.text='Introduce the student and project. Explain that evidence and decisions are as important as the page itself.'
    s=slide('Scope and requirements','8 FR · 7 NFR · 8 user stories · 8 acceptance criteria')
    text(s,.8,2.8,5.7,3.7,'Audience: recruiters, classmates and teachers\nEight content sections\nThree complete language versions',24)
    text(s,7,2.8,5.5,3.7,'Responsive and keyboard-accessible\nPrivacy and maintainable code\nNo backend or authentication',24)
    s=slide('Development history','Two iterations, meaningful commits and feedback')
    text(s,.8,2.8,5.6,3.8,'Iteration 1\nRequirements and content inventory\nWireframes, UML and prototype\nSeparate translation dictionaries',23)
    text(s,7,2.8,5.6,3.8,'Iteration 2\nPortrait and browser tests\nReview, fixes and refactoring\nHosting and final documentation',23)
    s=slide('Component architecture','Actual files and browser storage; no invented application classes')
    image(s,FIG/'components.png',.6,2.6,12.1,4.15)
    s=slide('Language-switching sequence','Validation, focused rendering helpers and optional storage')
    image(s,FIG/'sequence.png',.7,2.5,8.4,4.3)
    text(s,9.4,2.8,3.2,3.8,'Preserve anchor\nUpdate metadata\nKeep UI working if storage fails',20)
    s=slide('Features and visual design','Lo-fi palette, portrait and a consistent mobile layout')
    text(s,.8,2.8,6.5,3.6,'Education and completed subjects\nExtella and email-agent projects\nHobbies, plans and safe contact\nPrivacy statement and language controls',23)
    image(s,QA/'hosted-mobile-hero.png',8.5,2.5,3.4,4.3)
    s=slide('AI workflow and responsibility','Six real stages documented in ai/exchange-01.md through exchange-06.md')
    text(s,.8,2.8,5.8,3.8,'Planning / implementation / testing\nDebugging / refactoring / review\nPrompts, responses and evaluations',23)
    text(s,7,2.8,5.5,3.8,'Codex produced design and code\nStudent supplied content and feedback\nEnglish translations + exact originals',23)
    s=slide('Verification results','Automated results and participant reports are distinguished')
    text(s,.8,2.8,5.8,3.8,'19 local automated tests: PASS\n375 / 768 / 1440 px layouts\nKeyboard, storage failures and images\nEvery AC linked to a test',23)
    text(s,7,2.8,5.5,3.8,'12 reported manual results: PASS\nChrome and Firefox (reported)\nHTTPS browser checks retained\nNo claim of universal accessibility',23)
    s=slide('Challenges and review decisions','Fix the cause, verify the result and retain evidence')
    text(s,.8,2.8,5.8,3.8,'Local 404: script-relative server path\nImage upload and cache troubleshooting\nTest selector ambiguity corrected',23)
    text(s,7,2.8,5.5,3.8,'Preserve manual test rows\nTranslate project captions\nStable navigation + no-JS fallback\nServer contact form rejected',23)
    s=slide('Reflection and next steps','Clear requirements and feedback matter as much as generated code')
    text(s,.8,2.8,11.7,3.7,'Learned to connect requirements, design, tests and deployment.\nNext improvements: verified project links and selected activity photos.\nFinal release: confirm uploaded source, create v1.0, submit the full SHA.\n'+META['site_url'],23)
    deck.core_properties.title='TSIS 01 — Personal Portfolio'
    deck.core_properties.author=META['full_name']
    deck.save(OUT/'05_presentation.pptx')

if __name__=='__main__':
    for source,target,height in [('1440.png','hosted-desktop-hero.png',900),('375.png','hosted-mobile-hero.png',1200)]:
        with PILImage.open(ROOT/'docs/evidence/hosted'/source) as im:
            im.crop((0,0,im.width,min(height,im.height))).save(QA/target)
    build_report();build_ai();build_slides()
    print('Built 01_Report.pdf, 03_AI_Evidence.pdf and 05_presentation.pptx')
