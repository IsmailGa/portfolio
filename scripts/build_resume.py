import sys
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_RIGHT
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table,
                                TableStyle, Flowable, KeepTogether)

OUT = sys.argv[1]
BASE = float(sys.argv[2]) if len(sys.argv) > 2 else 9.1  # 9.1pt keeps it on one A4 page

NAVY = HexColor('#14213d')
BLUE = HexColor('#2f5fe0')
BLUE_T = HexColor('#3b6ae8')
INK = HexColor('#1f2633')
GRAY = HexColor('#6b7280')
LINE = HexColor('#dfe3ea')
HEAD_SUB = HexColor('#a9c1ff')

W, H = A4
M = 46
HEADER_H = 112

styles = {
    'body': ParagraphStyle('body', fontName='Helvetica', fontSize=BASE, leading=BASE * 1.38, textColor=INK),
    'bullet': ParagraphStyle('bullet', fontName='Helvetica', fontSize=BASE, leading=BASE * 1.36, textColor=INK,
                             leftIndent=11, bulletIndent=1, spaceAfter=0.6),
    'meta': ParagraphStyle('meta', fontName='Helvetica-Oblique', fontSize=BASE - 0.6, leading=BASE * 1.3, textColor=GRAY),
    'role': ParagraphStyle('role', fontName='Helvetica-Bold', fontSize=BASE + 1.3, leading=BASE * 1.5, textColor=NAVY),
    'date': ParagraphStyle('date', fontName='Helvetica-Bold', fontSize=BASE - 0.4, leading=BASE * 1.5, textColor=GRAY, alignment=TA_RIGHT),
    'section': ParagraphStyle('section', fontName='Helvetica-Bold', fontSize=BASE + 2.6, leading=BASE * 1.6, textColor=BLUE_T),
    'skillk': ParagraphStyle('skillk', fontName='Helvetica-Bold', fontSize=BASE, leading=BASE * 1.4, textColor=NAVY),
}


class Rule(Flowable):
    def __init__(self, width):
        super().__init__()
        self.width = width
        self.height = 4

    def draw(self):
        self.canv.setStrokeColor(LINE)
        self.canv.setLineWidth(0.8)
        self.canv.line(0, 2, self.width, 2)


def header(c, doc):
    c.saveState()
    c.setFillColor(NAVY)
    c.rect(0, H - HEADER_H, W, HEADER_H, stroke=0, fill=1)
    c.setFillColor(BLUE)
    c.rect(0, H - HEADER_H - 5, W, 5, stroke=0, fill=1)
    c.setFillColor(HexColor('#ffffff'))
    c.setFont('Helvetica-Bold', 27)
    c.drawString(M, H - 42, 'ISMAIL GAYRATOV')
    c.setFillColor(HEAD_SUB)
    c.setFont('Helvetica', 12.5)
    c.drawString(M, H - 62, 'Full-Stack Developer  |  Vue  |  React  |  TypeScript  |  Python / FastAPI')
    c.setFillColor(HexColor('#e6ecf7'))
    c.setFont('Helvetica', 8.6)
    c.drawString(M, H - 82, 'Tashkent, Uzbekistan   |   gaismail777@gmail.com   |   +998 77 488 7875')
    c.drawString(M, H - 95, 'github.com/IsmailGa   |   linkedin.com/in/ismail-gayratov-306386247   |   Telegram: @theiiisssaaa')
    c.restoreState()


doc = BaseDocTemplate(OUT, pagesize=A4, leftMargin=M, rightMargin=M, topMargin=HEADER_H + 14, bottomMargin=24,
                      title='Ismail Gayratov — Resume', author='Ismail Gayratov')
CW = W - 2 * M
doc.addPageTemplates([PageTemplate(id='p', frames=[Frame(M, 24, CW, H - HEADER_H - 14 - 24, id='f', leftPadding=0,
                                                         rightPadding=0, topPadding=0, bottomPadding=0)], onPage=header)])

story = []


def section(title):
    story.append(Spacer(1, 4))
    story.append(Paragraph(title, styles['section']))
    story.append(Rule(CW))
    story.append(Spacer(1, 1))


def job(role, company, date, meta, bullets):
    t = Table([[Paragraph(f'{role} <font color="#6b7280">— {company}</font>', styles['role']),
                Paragraph(date, styles['date'])]], colWidths=[CW * 0.72, CW * 0.28])
    t.setStyle(TableStyle([('LEFTPADDING', (0, 0), (-1, -1), 0), ('RIGHTPADDING', (0, 0), (-1, -1), 0),
                           ('TOPPADDING', (0, 0), (-1, -1), 0), ('BOTTOMPADDING', (0, 0), (-1, -1), 0),
                           ('VALIGN', (0, 0), (-1, -1), 'BOTTOM')]))
    block = [Spacer(1, 2.5), t, Paragraph(meta, styles['meta']), Spacer(1, 1.5)]
    block += [Paragraph(b, styles['bullet'], bulletText='•') for b in bullets]
    story.append(KeepTogether(block))


section('SUMMARY')
story.append(Paragraph(
    'Frontend / full-stack developer with 2+ years of experience in fintech, building a digital banking platform used by '
    '<b>2,000+ business clients</b>. Strong in Vue 3, React / Next.js and TypeScript, with a Python backend '
    '(FastAPI, Django). Introduced Feature-Sliced Design and automated testing into a production codebase, cutting build '
    'time by 70% and client complaints by 35%. Built and solely ran a Vue + Django platform with <b>~3,000 DAU</b>. '
    'Seeking a full-time remote role.', styles['body']))

section('EXPERIENCE')
job('Frontend Developer', 'Trustbank', 'Oct 2025 – Present', 'Digital Banking (DBO) / Fintech  |  Tashkent, Uzbekistan', [
    'Developed client-facing features and the internal admin panel for a digital banking platform serving '
    '<b>2,000+ business customers</b> (Vue 3, Vuetify, TypeScript).',
    'Restructured the project with <b>Feature-Sliced Design</b> architecture, making the codebase easier to navigate '
    'and speeding up onboarding of new developers.',
    'Removed legacy and dead code, <b>reducing the codebase by ~20%</b> and <b>cutting build time from 5 min to 1.5 min</b>.',
    'Introduced automated testing with Vitest: <b>20 unit and integration tests</b> on critical flows, reducing '
    'regressions after releases.',
    'Performed root-cause analysis of production incidents; <b>client complaints dropped by 35%</b> over a year.',
    'Worked in an Agile/Scrum team with backend, QA and design.',
])
job('Full-Stack Developer', 'YSLP (Youth Sports Leaders Program)', 'Apr 2026 – Oct 2026',
    'Sports Volunteering / Youth Leadership  |  Tashkent, Uzbekistan', [
    'Built from scratch and solely maintained the end-to-end platform of a national sports volunteering ecosystem: '
    'event registration with capacity tracking, shift and hour logging, leadership tracks and public leaderboards.',
    'Frontend in <b>Vue 3, TypeScript and Tailwind CSS</b>; backend and REST APIs in <b>Django, DRF and PostgreSQL</b> with '
    'role-based access for volunteers, coordinators, leaders and admins.',
    'Provisioned and hardened a <b>Linux VPS</b> (Nginx, SSL/TLS, Docker) with <b>GitLab CI/CD</b> zero-downtime deploys; '
    'serves <b>~3,000 DAU</b>, <b>9,000+ volunteers</b> and <b>54,000+ tracked hours</b>, including peak registration spikes.',
])
job('Frontend Developer', 'Multicard Payment', 'Jul 2025 – Sep 2025', 'Payments / Fintech  |  Tashkent, Uzbekistan', [
    'Refactored the payments module of the DBO systems of Multibank and Trustbank.',
    'Maintained the internal admin panel (Vue 3, Vuetify, Docker).',
    'Fixed <b>25 production bugs</b> and refactored 2–3 modules to improve maintainability.',
])
job('Full-Stack Developer', 'Anor Auto Zapchasti', 'Sep 2023 – Apr 2024', 'Automotive / E-commerce  |  Tashkent, Uzbekistan', [
    'Built a responsive, mobile-first corporate website from scratch with React and React Router, integrated with external APIs.',
    'Improved performance through image optimization, data caching and efficient state management.',
])
job('Frontend Developer (Internship)', 'Realsoft', 'Jun 2022 – Dec 2022', 'IT / Software Development  |  Tashkent, Uzbekistan', [
    'Developed web applications and websites within an internship program.',
])

section('SKILLS')
rows = [
    ('Frontend', 'Vue 3, React, Next.js, TypeScript, JavaScript, Pinia, Zustand, Vuetify, Tailwind CSS, HTML5, CSS3'),
    ('Backend', 'Python, FastAPI, Django, Django REST Framework, REST API, Node.js, Express'),
    ('Databases', 'PostgreSQL, MySQL, MongoDB'),
    ('Testing & DevOps', 'Vitest, Docker, Git, GitHub, GitLab CI/CD, Nginx, Linux VPS'),
    ('Practices', 'Feature-Sliced Design, Agile/Scrum, code refactoring, root-cause analysis'),
]
st = Table([[Paragraph(k, styles['skillk']), Paragraph(v, styles['body'])] for k, v in rows],
           colWidths=[CW * 0.19, CW * 0.81])
st.setStyle(TableStyle([('LEFTPADDING', (0, 0), (-1, -1), 0), ('RIGHTPADDING', (0, 0), (-1, -1), 0),
                        ('TOPPADDING', (0, 0), (-1, -1), 0.6), ('BOTTOMPADDING', (0, 0), (-1, -1), 0.6),
                        ('VALIGN', (0, 0), (-1, -1), 'TOP')]))
story.append(st)

section('EDUCATION')
et = Table([[Paragraph('<b>B.Sc. Information System Engineering</b> <font color="#6b7280">— Kimyo International '
                       'University in Tashkent</font>', styles['body']),
             Paragraph('2023 – 2027 (expected)', styles['date'])]], colWidths=[CW * 0.74, CW * 0.26])
et.setStyle(TableStyle([('LEFTPADDING', (0, 0), (-1, -1), 0), ('RIGHTPADDING', (0, 0), (-1, -1), 0),
                        ('TOPPADDING', (0, 0), (-1, -1), 0), ('BOTTOMPADDING', (0, 0), (-1, -1), 0)]))
story.append(et)

section('LANGUAGES')
story.append(Paragraph('<b>Russian</b> — Native   |   <b>English</b> — C1 (Advanced)', styles['body']))

doc.build(story)
print('pages', doc.page)
