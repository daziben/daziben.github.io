#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成站点占位图（轻量 SVG，单文件 <3KB，含业务语义）。
替换真实照片时保持同名文件即可，alt 文案写在 HTML 中。"""
import os, math

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'assets', 'images')
os.makedirs(OUT, exist_ok=True)

W, H = 800, 500

HEAD = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{alt}">
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0E1728"/><stop offset="1" stop-color="#101A2C"/></linearGradient>
<radialGradient id="glow" cx="{gx}" cy="{gy}" r="0.7"><stop offset="0" stop-color="#3B79E0" stop-opacity=".38"/><stop offset="1" stop-color="#3B79E0" stop-opacity="0"/></radialGradient>
<linearGradient id="stroke" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#5B94F5"/><stop offset="1" stop-color="#8FB6FF" stop-opacity=".35"/></linearGradient>
<pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="#1E2C47" stroke-width="1"/></pattern>
</defs>
<rect width="{w}" height="{h}" fill="url(#bg)"/>
<rect width="{w}" height="{h}" fill="url(#grid)" opacity=".55"/>
<rect width="{w}" height="{h}" fill="url(#glow)"/>
'''

FOOT = '''<rect x="10" y="10" width="780" height="480" rx="14" fill="none" stroke="#24334F" stroke-width="1.5"/>
<text x="34" y="470" font-family="Menlo,monospace" font-size="15" fill="#6C7A91" letter-spacing="2">{tag}</text>
</svg>
'''

def head(alt, gx='0.28', gy='0.28'):
    return HEAD.format(w=W, h=H, alt=alt, gx=gx, gy=gy)

def foot(tag):
    return FOOT.format(w=W, h=H, tag=tag)

def rr(x, y, w, h, r=10, fill='none', stroke='#5B94F5', sw=2, op=1):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" fill-opacity=".10" stroke="{stroke}" stroke-width="{sw}" opacity="{op}"/>'

def ln(x1, y1, x2, y2, stroke='url(#stroke)', sw=2, dash=''):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<path d="M{x1} {y1}L{x2} {y2}" fill="none" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round"{d} opacity=".9"/>'

def dot(cx, cy, r=6, fill='#8FB6FF'):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}"/>'

def hexa(cx, cy, r, stroke='#5B94F5', fill='#3B79E0', sw=2):
    pts = ' '.join(f'{cx + r*math.cos(math.radians(a)):.1f},{cy + r*math.sin(math.radians(a)):.1f}' for a in range(0, 360, 60))
    return f'<polygon points="{pts}" fill="{fill}" fill-opacity=".14" stroke="{stroke}" stroke-width="{sw}"/>'

def bar(x, y, w, h, fill='#5B94F5', op=.8, r=4):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" opacity="{op}"/>'

MOTIFS = {
'local-llm': lambda: (
    rr(70, 110, 250, 78) + rr(70, 200, 250, 78) + rr(70, 290, 250, 78, op=.75)
    + dot(96, 149) + dot(96, 239) + dot(96, 329)
    + ln(320, 149, 430, 250) + ln(320, 239, 430, 250) + ln(320, 329, 430, 250)
    + hexa(500, 250, 74) + hexa(500, 250, 40, sw=1.5)
    + ln(574, 250, 650, 250) + rr(650, 180, 96, 140, 12, op=.7)
    + bar(668, 206, 60, 12, op=.55) + bar(668, 230, 44, 12, op=.4) + bar(668, 254, 60, 12, op=.5) + bar(668, 278, 34, 12, op=.35)
    + '<text x="120" y="155" font-family="Menlo,monospace" font-size="16" fill="#AEBBCF">INTRANET</text>'
    + '<text x="470" y="256" font-family="Menlo,monospace" font-size="15" fill="#E8EEF7">LLM</text>'),
'agent': lambda: (
    hexa(400, 250, 86) + hexa(400, 250, 46, sw=1.5)
    + ''.join(ln(400, 250, 400 + 170*math.cos(math.radians(a)), 250 + 140*math.sin(math.radians(a)), dash='6 7') for a in range(0, 360, 60))
    + ''.join(dot(400 + 170*math.cos(math.radians(a)), 250 + 140*math.sin(math.radians(a)), 13, '#24334F') + dot(400 + 170*math.cos(math.radians(a)), 250 + 140*math.sin(math.radians(a)), 5) for a in range(0, 360, 60))
    + '<text x="368" y="256" font-family="Menlo,monospace" font-size="16" fill="#E8EEF7">AGENT</text>'),
'mcp': lambda: (
    rr(70, 200, 150, 100, 14) + rr(330, 200, 140, 100, 14) + rr(590, 130, 150, 80, 12, op=.8) + rr(590, 290, 150, 80, 12, op=.8)
    + ln(220, 250, 330, 250, sw=3) + ln(470, 235, 590, 170, dash='7 6') + ln(470, 265, 590, 330, dash='7 6')
    + dot(225, 250, 7) + dot(585, 170, 6) + dot(585, 330, 6)
    + '<text x="352" y="256" font-family="Menlo,monospace" font-size="16" fill="#E8EEF7">MCP</text>'
    + '<text x="620" y="176" font-family="Menlo,monospace" font-size="13" fill="#AEBBCF">TOOLS</text>'
    + '<text x="618" y="336" font-family="Menlo,monospace" font-size="13" fill="#AEBBCF">SKILLS</text>'),
'scheduling': lambda: (
    rr(80, 90, 130, 70, 12) + rr(80, 215, 130, 70, 12) + rr(80, 340, 130, 70, 12)
    + '<text x="104" y="132" font-family="Menlo,monospace" font-size="13" fill="#AEBBCF">DeepSeek</text>'
    + '<text x="112" y="257" font-family="Menlo,monospace" font-size="13" fill="#AEBBCF">Qwen</text>'
    + '<text x="118" y="382" font-family="Menlo,monospace" font-size="13" fill="#AEBBCF">Gemini</text>'
    + ''.join(ln(210, 125, 380, 245, dash='8 6') + ln(210, 250, 380, 250, dash='8 6') + ln(210, 375, 380, 255, dash='8 6') for _ in [0])
    + hexa(440, 250, 66) + ln(506, 250, 590, 180) + ln(506, 250, 590, 250) + ln(506, 250, 590, 320)
    + rr(590, 150, 130, 60, 10, op=.8) + rr(590, 222, 130, 60, 10, op=.9) + rr(590, 294, 130, 60, 10, op=.7)
    + bar(608, 172, 60, 14, op=.5) + bar(608, 244, 84, 14) + bar(608, 316, 48, 14, op=.4)
    + '<text x="404" y="256" font-family="Menlo,monospace" font-size="13" fill="#E8EEF7">ROUTER</text>'),
'knowledge': lambda: (
    rr(90, 110, 170, 260, 12) + rr(120, 140, 170, 260, 12, op=.8) + rr(150, 170, 170, 260, 12, op=.55)
    + bar(170, 200, 120, 12, op=.45) + bar(170, 226, 96, 12, op=.35) + bar(170, 252, 120, 12, op=.45)
    + ln(390, 250, 470, 250, dash='7 6') + '<circle cx="540" cy="250" r="56" fill="none" stroke="#5B94F5" stroke-width="2.5"/>'
    + ln(580, 290, 632, 342, sw=4) + '<text x="512" y="258" font-family="Menlo,monospace" font-size="16" fill="#E8EEF7">RAG</text>'
    + rr(660, 160, 100, 190, 12, op=.7) + bar(678, 186, 64, 12, op=.4) + bar(678, 212, 44, 12, op=.3) + bar(678, 238, 64, 12, op=.4) + bar(678, 264, 36, 12, op=.28)
    + dot(392, 250, 6)),
'hardware': lambda: (
    rr(300, 150, 200, 200, 16, stroke='#8FB6FF', sw=2.5) + rr(340, 190, 120, 120, 10, stroke='#5B94F5', sw=1.5)
    + ''.join(ln(x, 150, x, 100) + ln(x, 350, x, 400) for x in range(330, 481, 30))
    + ''.join(ln(300, y, 250, y) + ln(500, y, 550, y) for y in range(180, 331, 30))
    + '<text x="360" y="256" font-family="Menlo,monospace" font-size="15" fill="#E8EEF7">M · GPU</text>'
    + '<path d="M600 180a70 70 0 0 1 0 140" fill="none" stroke="#5B94F5" stroke-width="2.5"/>'
    + '<path d="M620 200a50 50 0 0 1 0 100" fill="none" stroke="#8FB6FF" stroke-width="2" opacity=".7"/>'
    + ln(110, 300, 110, 200, sw=3) + '<path d="M92 222l18-24 18 24" fill="none" stroke="#8FB6FF" stroke-width="2.5"/>'
    + bar(140, 300, 12, 40, op=.35) + bar(162, 280, 12, 60, op=.5) + bar(184, 250, 12, 90, op=.7) + bar(206, 220, 12, 120)),
'website': lambda: (
    rr(90, 90, 620, 320, 16, stroke='#8FB6FF')
    + ln(90, 148, 710, 148, sw=1.5) + dot(120, 119, 6, '#6C7A91') + dot(142, 119, 6, '#6C7A91') + dot(164, 119, 6, '#6C7A91')
    + bar(220, 110, 300, 18, fill='#24334F', op=1, r=9)
    + bar(130, 190, 220, 26) + bar(130, 234, 300, 14, op=.4) + bar(130, 258, 260, 14, op=.32)
    + rr(130, 296, 140, 44, 8) + rr(292, 296, 140, 44, 8, op=.6)
    + rr(480, 190, 190, 150, 12, op=.75) + bar(502, 214, 150, 14, op=.35) + bar(502, 240, 110, 14, op=.3) + bar(502, 266, 150, 14, op=.35) + bar(502, 292, 80, 14, op=.25)
    + ln(130, 380, 300, 380, sw=1.5, dash='5 5')),
'team': lambda: (
    rr(80, 140, 200, 220, 14) + rr(300, 140, 200, 220, 14, op=.8) + rr(520, 140, 200, 220, 14, op=.6)
    + ''.join(dot(180, y, 4, '#8FB6FF') for y in (180, 210, 240)) + ''.join(dot(400, y, 4, '#8FB6FF') for y in (180, 210, 240))
    + bar(110, 280, 140, 14, op=.4) + bar(330, 280, 140, 14, op=.35) + bar(550, 280, 140, 14, op=.3)
    + bar(110, 306, 96, 14, op=.3) + bar(330, 306, 120, 14, op=.25) + bar(550, 306, 80, 14, op=.22)
    + '<text x="120" y="172" font-family="Menlo,monospace" font-size="13" fill="#AEBBCF">01 CONSULT</text>'
    + '<text x="340" y="172" font-family="Menlo,monospace" font-size="13" fill="#AEBBCF">02 DELIVER</text>'
    + '<text x="560" y="172" font-family="Menlo,monospace" font-size="13" fill="#AEBBCF">03 OPERATE</text>'),
'dashboard': lambda: (
    rr(80, 110, 640, 280, 14) + ln(80, 170, 720, 170, sw=1.5)
    + bar(110, 130, 130, 22, r=6) + bar(420, 130, 260, 22, fill='#24334F', op=1, r=6)
    + ''.join(ln(110, 340, 190, 340) + ln(110, 290, 190, 290) for _ in [0])
    + '<path d="M120 330L200 280L280 300L360 240L440 258L520 208L600 226L680 188" fill="none" stroke="url(#stroke)" stroke-width="3"/>'
    + ''.join(dot(x, y, 5) for x, y in [(200, 280), (360, 240), (520, 208), (680, 188)])
    + bar(120, 200, 40, 130, fill='#24334F', op=1) + bar(172, 236, 40, 94, fill='#24334F', op=1)
    + bar(620, 300, 84, 30, op=.35) + bar(620, 336, 60, 30, op=.28) + ln(110, 340, 690, 340, sw=1.5, dash='4 6')),
'folder': lambda: (
    rr(120, 150, 240, 200, 14) + rr(150, 180, 240, 200, 14, op=.7) + rr(180, 210, 240, 200, 14, op=.45)
    + ''.join(bar(210 + i * 0, 240 + i * 26, 180 - i * 30, 12, op=.4 - i * .08) for i in range(4))
    + ln(470, 250, 540, 250, dash='6 6') + rr(560, 160, 130, 180, 12)
    + bar(582, 190, 88, 12, op=.4) + bar(582, 214, 60, 12, op=.3) + bar(582, 238, 88, 12, op=.4) + bar(582, 262, 50, 12, op=.28) + bar(582, 286, 74, 12, op=.34)
    + dot(472, 250, 6)),
'network': lambda: (
    ''.join(hexa(cx, cy, 34, sw=1.6) for cx, cy in [(180, 170), (400, 130), (620, 170), (180, 330), (400, 370), (620, 330)])
    + ln(214, 170, 366, 130) + ln(434, 130, 586, 170) + ln(214, 330, 366, 370) + ln(434, 370, 586, 330)
    + ln(180, 204, 180, 296, dash='6 6') + ln(620, 204, 620, 296, dash='6 6') + ln(400, 164, 400, 336, dash='6 6')
    + dot(400, 250, 18, '#24334F') + dot(400, 250, 7)
    + ln(400, 250, 180, 170, sw=1.2, dash='4 6') + ln(400, 250, 620, 330, sw=1.2, dash='4 6')),
'chart': lambda: (
    rr(90, 110, 620, 280, 14) + '<circle cx="400" cy="250" r="92" fill="none" stroke="#24334F" stroke-width="26"/>'
    + '<path d="M400 158a92 92 0 0 1 79 138" fill="none" stroke="#5B94F5" stroke-width="26"/>'
    + '<path d="M479 296a92 92 0 0 1 -119 42" fill="none" stroke="#8FB6FF" stroke-width="26" opacity=".65"/>'
    + '<text x="374" y="258" font-family="Menlo,monospace" font-size="20" fill="#E8EEF7">76%</text>'
    + bar(120, 150, 90, 16, r=6, op=.4) + bar(120, 180, 60, 12, r=6, op=.28)
    + bar(590, 330, 90, 16, r=6, op=.4) + bar(620, 360, 60, 12, r=6, op=.28)),
}

IMAGES = [
    ('hero-local-llm-deployment.svg', '沈阳私有大模型内网部署架构示意', 'local-llm', 'LOCAL LLM · INTRANET ONLY'),
    ('about-team-delivery.svg', '沈阳鼎资科技 AI 交付流程与技术服务团队', 'team', 'DELIVERY PROCESS'),
    ('solution-private-llm.svg', '沈阳本地大模型私有化部署内网推理方案', 'local-llm', 'PRIVATE DEPLOY'),
    ('solution-agent.svg', '沈阳 AI 智能体定制与自动化工作流', 'agent', 'AGENT WORKFLOW'),
    ('solution-mcp.svg', 'MCP 协议工具调用与 Skill 插件扩展架构', 'mcp', 'MCP · TOOLS · SKILL'),
    ('solution-model-scheduling.svg', 'DeepSeek 通义 Gemini 多模型统一调度与推理加速', 'scheduling', 'MODEL ROUTER'),
    ('solution-knowledge-base.svg', '企业私有知识库智能检索与文档 AI 问答', 'knowledge', 'PRIVATE KB · RAG'),
    ('solution-hardware.svg', 'Mac M 系列与企业工作站大模型量化调优散热策略', 'hardware', 'HW TUNING'),
    ('solution-website.svg', '沈阳中小企业静态官网定制与 SEO 优化建站', 'website', 'STATIC SITE · SEO'),
    ('case-manufacturing.svg', '沈阳装备制造企业私有知识库与图纸检索案例', 'folder', 'CASE · MANUFACTURE'),
    ('case-retail.svg', '沈阳零售连锁门店 AI 智能体导购与运营问答案例', 'dashboard', 'CASE · RETAIL'),
    ('case-legal.svg', '沈阳法律服务机构私有文档 AI 问答与合规知识库案例', 'knowledge', 'CASE · LEGAL'),
    ('case-medical.svg', '沈阳医疗健康机构内网大模型部署与质控问答案例', 'chart', 'CASE · MEDICAL'),
    ('case-education.svg', '沈阳教育培训行业 AI 智能体课程助手与知识库案例', 'agent', 'CASE · EDUCATION'),
    ('case-government.svg', '沈阳政企单位本地大模型部署与信息安全合规案例', 'network', 'CASE · GOV & ENTERPRISE'),
    ('og-share.svg', '沈阳鼎资科技 AI 私有化部署与企业智能化服务', 'local-llm', 'SHENYANG DINGZI TECH'),
]

for name, alt, motif, tag in IMAGES:
    svg = head(alt) + MOTIFS[motif]() + foot(tag)
    with open(os.path.join(OUT, name), 'w', encoding='utf-8') as f:
        f.write(svg)

# 1:1 OG 备用图与 logo / favicon
LOGO = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="沈阳鼎资科技 Logo">
<rect width="120" height="120" rx="26" fill="#0E1728"/>
<rect x="4" y="4" width="112" height="112" rx="22" fill="none" stroke="#24334F" stroke-width="2"/>
<path d="M36 84V36h22a24 24 0 0 1 0 48H48" fill="none" stroke="#5B94F5" stroke-width="9" stroke-linecap="round"/>
<path d="M66 36l18 48" stroke="#8FB6FF" stroke-width="9" stroke-linecap="round" opacity=".8"/>
<circle cx="84" cy="36" r="6" fill="#8FB6FF"/>
</svg>
'''
with open(os.path.join(OUT, 'logo-mark.svg'), 'w', encoding='utf-8') as f:
    f.write(LOGO)
with open(os.path.join(ROOT, 'favicon.svg'), 'w', encoding='utf-8') as f:
    f.write(LOGO.replace('viewBox="0 0 120 120" width="120" height="120"', 'viewBox="0 0 120 120" width="64" height="64"'))

print('images:', len(IMAGES) + 1)
for f_ in sorted(os.listdir(OUT)):
    print(' ', f_, os.path.getsize(os.path.join(OUT, f_)), 'bytes')
