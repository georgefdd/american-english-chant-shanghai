#!/usr/bin/env python3
"""
生成 Anthony 四年级预习 Chant 材料 PDF
基于 reportlab，A4页面，适合小学生阅读
"""

import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm, cm
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT
from reportlab.lib.colors import HexColor, white, black
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, KeepTogether, HRFlowable
)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

# ─── 字体注册 ───
FONT_PATHS = {
    'WenQuanYiMicroHei': '/usr/share/fonts/truetype/wqy/wqy-microhei.ttc',
    'WenQuanYiZenHei': '/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc',
}

cn_font = None
cn_font_bold = None

for name, path in FONT_PATHS.items():
    if os.path.exists(path):
        try:
            pdfmetrics.registerFont(TTFont(name, path))
            if cn_font is None:
                cn_font = name
            if cn_font_bold is None:
                cn_font_bold = name
        except:
            pass

if cn_font is None:
    cn_font = 'Helvetica'
    cn_font_bold = 'Helvetica-Bold'

if cn_font_bold is None:
    cn_font_bold = cn_font

# ─── 配色 ───
PRIMARY = HexColor('#1E3A8A')      # 深蓝
SECONDARY = HexColor('#3B82F6')    # 亮蓝
ACCENT = HexColor('#F59E0B')       # 橙色
TEXT_DARK = HexColor('#1F2937')    # 正文深色
TEXT_MID = HexColor('#4B5563')     # 正文中色
TEXT_LIGHT = HexColor('#6B7280')   # 辅助文字
BG_LIGHT = HexColor('#EFF6FF')     # 浅蓝背景
BG_YELLOW = HexColor('#FFFBEB')    # 浅黄背景
BG_GREEN = HexColor('#F0FDF4')     # 浅绿背景
BG_RED = HexColor('#FEF2F2')       # 浅红背景
BORDER_BLUE = HexColor('#BFDBFE')
BORDER_YELLOW = HexColor('#FDE68A')
BORDER_GREEN = HexColor('#BBF7D0')

# ─── 样式 ───
styles = getSampleStyleSheet()

style_title = ParagraphStyle(
    'ChantTitle', parent=styles['Title'],
    fontName=cn_font_bold, fontSize=22, leading=28,
    textColor=PRIMARY, alignment=TA_CENTER, spaceAfter=6*mm
)

style_subtitle = ParagraphStyle(
    'ChantSubtitle', parent=styles['Normal'],
    fontName=cn_font, fontSize=11, leading=15,
    textColor=TEXT_MID, alignment=TA_CENTER, spaceAfter=4*mm
)

style_section = ParagraphStyle(
    'ChantSection', parent=styles['Heading2'],
    fontName=cn_font_bold, fontSize=15, leading=20,
    textColor=PRIMARY, spaceBefore=6*mm, spaceAfter=3*mm
)

style_subsection = ParagraphStyle(
    'ChantSubSection', parent=styles['Heading3'],
    fontName=cn_font_bold, fontSize=13, leading=17,
    textColor=SECONDARY, spaceBefore=4*mm, spaceAfter=2*mm
)

style_body = ParagraphStyle(
    'ChantBody', parent=styles['Normal'],
    fontName=cn_font, fontSize=12, leading=18,
    textColor=TEXT_DARK, spaceAfter=2*mm
)

style_chant = ParagraphStyle(
    'ChantLine', parent=styles['Normal'],
    fontName='Courier', fontSize=13, leading=20,
    textColor=TEXT_DARK, spaceAfter=1*mm,
    leftIndent=5*mm
)

style_chant_cn = ParagraphStyle(
    'ChantCN', parent=styles['Normal'],
    fontName=cn_font, fontSize=11, leading=16,
    textColor=TEXT_MID, spaceAfter=1*mm,
    leftIndent=5*mm
)

style_action = ParagraphStyle(
    'ActionNote', parent=styles['Normal'],
    fontName=cn_font, fontSize=10, leading=14,
    textColor=ACCENT, spaceAfter=1*mm,
    leftIndent=5*mm
)

style_tip = ParagraphStyle(
    'TipText', parent=styles['Normal'],
    fontName=cn_font, fontSize=11, leading=16,
    textColor=TEXT_DARK, spaceAfter=2*mm,
    leftIndent=3*mm, rightIndent=3*mm
)

style_tip_title = ParagraphStyle(
    'TipTitle', parent=styles['Normal'],
    fontName=cn_font_bold, fontSize=12, leading=16,
    textColor=PRIMARY, spaceAfter=2*mm,
    leftIndent=3*mm
)

style_rule = ParagraphStyle(
    'RuleText', parent=styles['Normal'],
    fontName=cn_font, fontSize=12, leading=18,
    textColor=TEXT_DARK, spaceAfter=1*mm,
    leftIndent=3*mm, rightIndent=3*mm,
    alignment=TA_CENTER
)

style_footer = ParagraphStyle(
    'FooterText', parent=styles['Normal'],
    fontName=cn_font, fontSize=9, leading=12,
    textColor=TEXT_LIGHT, alignment=TA_CENTER
)

style_small = ParagraphStyle(
    'SmallText', parent=styles['Normal'],
    fontName=cn_font, fontSize=10, leading=14,
    textColor=TEXT_MID, spaceAfter=1*mm
)

style_table_header = ParagraphStyle(
    'TableHeader', parent=styles['Normal'],
    fontName=cn_font_bold, fontSize=11, leading=15,
    textColor=white, alignment=TA_CENTER
)

style_table_cell = ParagraphStyle(
    'TableCell', parent=styles['Normal'],
    fontName=cn_font, fontSize=11, leading=15,
    textColor=TEXT_DARK, alignment=TA_CENTER
)


# ─── 辅助函数 ───
def make_box(elements, bg_color=BG_LIGHT, border_color=BORDER_BLUE, padding=8):
    """创建带背景色的内容框"""
    inner = []
    for e in elements:
        inner.append([e])
    t = Table(inner, colWidths=[160*mm])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), bg_color),
        ('BOX', (0, 0), (-1, -1), 0.5, border_color),
        ('TOPPADDING', (0, 0), (-1, -1), padding),
        ('BOTTOMPADDING', (0, 0), (-1, -1), padding),
        ('LEFTPADDING', (0, 0), (-1, -1), padding+2),
        ('RIGHTPADDING', (0, 0), (-1, -1), padding+2),
    ]))
    return t


def chant_line(text):
    """生成一行chant文本"""
    return Paragraph(text.replace(' ', '&nbsp;'), style_chant)


def action_note(text):
    """生成动作提示"""
    return Paragraph(f'🎯 {text}', style_action)


# ─── 页眉页脚 ───
def header_footer(canvas, doc):
    canvas.saveState()
    w, h = A4
    
    # 页眉
    canvas.setFillColor(PRIMARY)
    canvas.rect(0, h - 18*mm, w, 18*mm, fill=1, stroke=0)
    canvas.setFillColor(white)
    canvas.setFont(cn_font_bold, 10)
    canvas.drawString(15*mm, h - 12*mm, '🎵 美式英语韵律课堂 - 沪教版')
    canvas.setFont(cn_font, 9)
    canvas.drawRightString(w - 15*mm, h - 10*mm, 'Anthony | 4A Module 1 | 2026-07-08')
    
    # 页脚
    canvas.setFillColor(TEXT_LIGHT)
    canvas.setFont(cn_font, 8)
    canvas.drawCentredString(w/2, 8*mm, f'第 {doc.page} 页  |  基于 Jazz Chants 教学法  |  Anthony，加油！🐲')
    
    canvas.restoreState()


# ─── 构建文档 ───
output_path = 'skills/american-english-chant-shanghai/output/anthony_4A_module1_push1.pdf'
doc = SimpleDocTemplate(
    output_path,
    pagesize=A4,
    leftMargin=15*mm, rightMargin=15*mm,
    topMargin=22*mm, bottomMargin=18*mm
)

story = []

# ═══════ 封面信息区 ═══════
story.append(Spacer(1, 5*mm))
story.append(Paragraph('美式英语韵律课堂', style_title))
story.append(Paragraph('四年级上学期 Module 1 · 第1次推送', style_subtitle))

# 信息卡片
info_data = [
    [Paragraph('👤 学生', style_small), Paragraph('📚 教材', style_small),
     Paragraph('🎯 语法重点', style_small), Paragraph('⏰ 用时', style_small)],
    [Paragraph('Anthony', style_table_cell), Paragraph('4A 沪教版', style_table_cell),
     Paragraph('一般现在时 vs 现在进行时', style_table_cell), Paragraph('18分钟', style_table_cell)],
]
info_table = Table(info_data, colWidths=[38*mm, 38*mm, 52*mm, 28*mm])
info_table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), BG_LIGHT),
    ('BACKGROUND', (0, 1), (-1, 1), white),
    ('BOX', (0, 0), (-1, -1), 0.5, BORDER_BLUE),
    ('INNERGRID', (0, 0), (-1, -1), 0.3, BORDER_BLUE),
    ('TOPPADDING', (0, 0), (-1, -1), 4),
    ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
    ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
]))
story.append(info_table)
story.append(Spacer(1, 6*mm))

# ═══════ 第一部分：节奏热身 ═══════
story.append(Paragraph('【第一部分】节奏热身（3分钟）', style_section))
story.append(Paragraph('🎤 Body Beat — 跟着拍子做，越来越快！', style_body))

warmup_lines = [
    ('<b>Level 1 — 慢速 ♩=72</b>', ''),
    ('（拍手）Clap! （拍腿）Slap! （跺脚）Stamp! （响指）Snap!', ''),
    ('', ''),
    ('<b>Level 2 — 中速 ♩=88</b>', ''),
    ('（拍手）Clap-clap! （拍腿）Slap-slap!', ''),
    ('（跺脚）Stamp-stamp! （响指）Snap-snap!', ''),
    ('', ''),
    ('<b>Level 3 — 快速 ♩=96</b>', ''),
    ('（拍手）Clap-clap-clap! （拍腿）Slap-slap-slap!', ''),
    ('（跺脚）Stamp-stamp-stamp! （响指）Snap-snap-snap!', ''),
]
for en, cn in warmup_lines:
    if en:
        story.append(chant_line(en))
    elif cn:
        story.append(Paragraph(cn, style_chant_cn))
    else:
        story.append(Spacer(1, 1*mm))

story.append(Spacer(1, 2*mm))
story.append(make_box([
    Paragraph('💡 家长提示', style_tip_title),
    Paragraph('节奏热身不涉及语法，目的是让孩子进入"英语节奏模式"。拍错没关系，开心就好！', style_tip),
], BG_YELLOW, BORDER_YELLOW))

# ═══════ 第二部分：核心语法 Chant ═══════
story.append(PageBreak())
story.append(Paragraph('【第二部分】核心语法 Chant（8分钟）', style_section))
story.append(Paragraph('🎵 Tense Contrast Chant：《每天做 vs 正在做》', style_subsection))

meta_text = '节奏：4/4拍 ｜ 速度：♩=96（中快速） ｜ 核心对比：一般现在时（习惯）vs 现在进行时（正在发生）'
story.append(Paragraph(meta_text, style_small))
story.append(Spacer(1, 3*mm))

# 信号词
story.append(Paragraph('<b>🔑 先记住关键信号词：</b>', style_body))
story.append(chant_line('（拍手）EV-ery DAY  （跺脚）RIGHT NOW'))
story.append(chant_line('（拍手）EV-ery DAY  （跺脚）RIGHT NOW'))
story.append(chant_line('（拍腿）每 天 做   （摇手）正 在 做'))
story.append(chant_line('（举手）信号词，看明白！'))
story.append(Spacer(1, 3*mm))

# 第一段
story.append(Paragraph('<b>第一段：I 的对比</b>', style_body))
chant_block_1 = [
    '（拍手）Ev-ery DAY |（拍手）I PLAY |（拍手）foot-ball |（跺脚）Yeah!',
    '（跺脚）Right NOW |（跺脚）I am PLAY-ing |（跺脚）foot-ball |（拍手）Yeah!',
    '',
    '（拍手）Ev-ery DAY |（拍手）I READ |（拍手）a BOOK |（跺脚）Yeah!',
    '（跺脚）Right NOW |（跺脚）I am READ-ing |（跺脚）a BOOK |（拍手）Yeah!',
    '',
    '→ 重复一遍！',
]
for line in chant_block_1:
    if line:
        story.append(chant_line(line))
    else:
        story.append(Spacer(1, 1*mm))

story.append(Spacer(1, 3*mm))

# 第二段
story.append(Paragraph('<b>第二段：He/She 的对比（注意三单加 s！）</b>', style_body))
chant_block_2 = [
    '（拍手）Ev-ery DAY |（拍手）He PLAYS |（拍手）foot-ball |（跺脚）Yeah!',
    '（跺脚）Right NOW |（跺脚）He is PLAY-ing |（跺脚）foot-ball |（拍手）Yeah!',
    '',
    '（拍手）Ev-ery DAY |（拍手）She SINGS |（拍手）a SONG |（跺脚）Yeah!',
    '（跺脚）Right NOW |（跺脚）She is SING-ing |（跺脚）a SONG |（拍手）Yeah!',
    '',
    '（拍手）Ev-ery DAY |（拍手）She READS |（拍手）a BOOK |（跺脚）Yeah!',
    '（跺脚）Right NOW |（跺脚）She is READ-ing |（跺脚）a BOOK |（拍手）Yeah!',
    '',
    '→ 重复一遍！',
]
for line in chant_block_2:
    if line:
        story.append(chant_line(line))
    else:
        story.append(Spacer(1, 1*mm))

story.append(Spacer(1, 3*mm))

# 第三段
story.append(Paragraph('<b>第三段：They/We 的对比</b>', style_body))
chant_block_3 = [
    '（拍手）Ev-ery DAY |（拍手）They RUN |（拍手）in the PARK |（跺脚）Yeah!',
    '（跺脚）Right NOW |（跺脚）They are RUN-ning |（跺脚）in the PARK |（拍手）Yeah!',
    '',
    '（拍手）Ev-ery DAY |（拍手）We SWIM |（拍手）in the POOL |（跺脚）Yeah!',
    '（跺脚）Right NOW |（跺脚）We are SWIM-ming |（跺脚）in the POOL |（拍手）Yeah!',
    '',
    '（拍手）Ev-ery DAY |（拍手）They DANCE |（拍手）at SCHOOL |（跺脚）Yeah!',
    '（跺脚）Right NOW |（跺脚）They are DANC-ing |（跺脚）at SCHOOL |（拍手）Yeah!',
    '',
    '→ 加速！再来一遍！',
]
for line in chant_block_3:
    if line:
        story.append(chant_line(line))
    else:
        story.append(Spacer(1, 1*mm))

story.append(Spacer(1, 3*mm))

# 第四段 快速切换
story.append(Paragraph('<b>第四段：快速切换挑战！</b>', style_body))
story.append(Paragraph('🎯 家长随机喊 "Every day!" 或 "Right now!"，孩子快速接对应句子：', style_small))
story.append(Spacer(1, 2*mm))

switch_data = [
    [Paragraph('家长喊', style_table_header), Paragraph('孩子接', style_table_header)],
    [Paragraph('Every day!', style_table_cell), Paragraph('I play football!', style_table_cell)],
    [Paragraph('Right now!', style_table_cell), Paragraph('I am playing football!', style_table_cell)],
    [Paragraph('Every day!', style_table_cell), Paragraph('She sings a song!', style_table_cell)],
    [Paragraph('Right now!', style_table_cell), Paragraph('She is singing a song!', style_table_cell)],
    [Paragraph('Every day!', style_table_cell), Paragraph('They swim in the pool!', style_table_cell)],
    [Paragraph('Right now!', style_table_cell), Paragraph('They are swimming in the pool!', style_table_cell)],
]
switch_table = Table(switch_data, colWidths=[45*mm, 80*mm])
switch_table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), PRIMARY),
    ('BACKGROUND', (0, 1), (0, -1), BG_LIGHT),
    ('BACKGROUND', (1, 1), (-1, -1), white),
    ('BOX', (0, 0), (-1, -1), 0.5, BORDER_BLUE),
    ('INNERGRID', (0, 0), (-1, -1), 0.3, BORDER_BLUE),
    ('TOPPADDING', (0, 0), (-1, -1), 3),
    ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
    ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
]))
story.append(switch_table)
story.append(Spacer(1, 4*mm))

# 结尾合拍
story.append(Paragraph('<b>结尾：全体合拍</b>', style_body))
story.append(chant_line('（拍手×2）Ev-ery DAY! （跺脚×2）Right NOW!'))
story.append(chant_line('（拍腿×2）习 惯 动 作! （摇手×2）正 在 进 行!'))
story.append(chant_line('（拍手）ADD -ing —（跺脚）正在做！'))
story.append(chant_line('（举手）YES!'))

story.append(Spacer(1, 4*mm))

# 中文口诀
story.append(make_box([
    Paragraph('🎯 时态对比口诀', style_tip_title),
    Paragraph('每天做，一般现在时，动词原形（三单加 s）', style_tip),
    Paragraph('信号词：every day, usually, always, often, sometimes', style_tip),
    Paragraph('正在做，现在进行时，be + ing 不能忘！', style_tip),
    Paragraph('信号词：now, right now, look, listen!', style_tip),
    Paragraph('I/You/We/They → am/is/are + doing  |  He/She → is + doing', style_tip),
], BG_YELLOW, BORDER_YELLOW))

# ═══════ 第三部分：词汇 Chant ═══════
story.append(PageBreak())
story.append(Paragraph('【第三部分】词汇 Chant（5分钟）', style_section))
story.append(Paragraph('🎵 Activities Chant：《我每天做什么？》', style_subsection))
story.append(Paragraph('节奏：4/4拍 ｜ 速度：♩=96 ｜ 词汇来源：4A Module 1 核心词汇', style_small))
story.append(Spacer(1, 3*mm))

# 运动类
story.append(Paragraph('<b>第一段：运动类</b>', style_body))
story.append(chant_line('（拍手）I PLAY （拍手）FOOT-ball!'))
story.append(chant_line('（拍手）I PLAY （拍手）BAS-ket-ball!'))
story.append(chant_line('（拍腿）I PLAY （拍腿）TABLE TENNIS!'))
story.append(chant_line('（跺脚）Ev-ery DAY! （跺脚）Ev-ery DAY!'))
story.append(Paragraph('→ 重复一遍！', style_small))
story.append(Spacer(1, 3*mm))

# 技能类
story.append(Paragraph('<b>第二段：技能类</b>', style_body))
story.append(chant_line('（拍手）I READ （拍手）a BOOK!'))
story.append(chant_line('（拍手）I DRAW （拍手）a PICTURE!'))
story.append(chant_line('（拍腿）I WRITE （拍腿）some WORDS!'))
story.append(chant_line('（跺脚）Ev-ery DAY! （跺脚）Ev-ery DAY!'))
story.append(Paragraph('→ 重复一遍！', style_small))
story.append(Spacer(1, 3*mm))

# 频率副词
story.append(Paragraph('<b>第三段：频率副词融入</b>', style_body))
story.append(chant_line('（拍手）I AL-ways （拍手）READ a book!'))
story.append(chant_line('（拍手）I OF-ten （拍手）PLAY foot-ball!'))
story.append(chant_line('（拍腿）I SOME-times （拍腿）DRAW a pic-ture!'))
story.append(chant_line('（跺脚）I NEVER （跺脚）COOK! Ha ha ha!'))
story.append(Spacer(1, 2*mm))
story.append(make_box([
    Paragraph('💡 频率递减：always（总是）> often（经常）> sometimes（有时）> never（从不）', style_tip),
    Paragraph('让孩子替换自己的活动，编3句！', style_tip),
], BG_GREEN, BORDER_GREEN))
story.append(Spacer(1, 3*mm))

# 词汇表
story.append(Paragraph('<b>📝 本次词汇清单</b>', style_body))
vocab_data = [
    [Paragraph('英文', style_table_header), Paragraph('中文', style_table_header), Paragraph('节奏拆分', style_table_header)],
    [Paragraph('football', style_table_cell), Paragraph('足球', style_table_cell), Paragraph('FOOT-ball', style_table_cell)],
    [Paragraph('basketball', style_table_cell), Paragraph('篮球', style_table_cell), Paragraph('BAS-ket-ball', style_table_cell)],
    [Paragraph('table tennis', style_table_cell), Paragraph('乒乓球', style_table_cell), Paragraph('TA-ble TEN-nis', style_table_cell)],
    [Paragraph('ride a bike', style_table_cell), Paragraph('骑自行车', style_table_cell), Paragraph('RIDE a BIKE', style_table_cell)],
    [Paragraph('always', style_table_cell), Paragraph('总是', style_table_cell), Paragraph('AL-ways', style_table_cell)],
    [Paragraph('often', style_table_cell), Paragraph('经常', style_table_cell), Paragraph('OF-ten', style_table_cell)],
    [Paragraph('sometimes', style_table_cell), Paragraph('有时', style_table_cell), Paragraph('SOME-times', style_table_cell)],
    [Paragraph('never', style_table_cell), Paragraph('从不', style_table_cell), Paragraph('NEV-er', style_table_cell)],
    [Paragraph('together', style_table_cell), Paragraph('一起', style_table_cell), Paragraph('to-GETH-er', style_table_cell)],
    [Paragraph('well', style_table_cell), Paragraph('好（副词）', style_table_cell), Paragraph('WELL', style_table_cell)],
    [Paragraph('badly', style_table_cell), Paragraph('差（副词）', style_table_cell), Paragraph('BAD-ly', style_table_cell)],
]
vocab_table = Table(vocab_data, colWidths=[45*mm, 35*mm, 45*mm])
vocab_table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), PRIMARY),
    ('ROWBACKGROUNDS', (0, 1), (-1, -1), [white, BG_LIGHT]),
    ('BOX', (0, 0), (-1, -1), 0.5, BORDER_BLUE),
    ('INNERGRID', (0, 0), (-1, -1), 0.3, BORDER_BLUE),
    ('TOPPADDING', (0, 0), (-1, -1), 3),
    ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
    ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
]))
story.append(vocab_table)

# ═══════ 第四部分：趣味挑战 ═══════
story.append(PageBreak())
story.append(Paragraph('【第四部分】趣味挑战（4分钟）', style_section))

# 挑战1
story.append(Paragraph('挑战1：时态快判（1分钟）', style_subsection))
story.append(Paragraph('家长读句子，孩子判断：拍手 = 一般现在时，跺脚 = 现在进行时', style_body))
story.append(Spacer(1, 2*mm))

challenge1_data = [
    [Paragraph('#', style_table_header), Paragraph('句子', style_table_header), Paragraph('答案', style_table_header)],
    [Paragraph('1', style_table_cell), Paragraph('I play football every day.', style_table_cell), Paragraph('拍手 ✅', style_table_cell)],
    [Paragraph('2', style_table_cell), Paragraph('She is reading a book now.', style_table_cell), Paragraph('跺脚 ✅', style_table_cell)],
    [Paragraph('3', style_table_cell), Paragraph('They swim in the pool.', style_table_cell), Paragraph('拍手 ✅', style_table_cell)],
    [Paragraph('4', style_table_cell), Paragraph('He is drawing a picture.', style_table_cell), Paragraph('跺脚 ✅', style_table_cell)],
    [Paragraph('5', style_table_cell), Paragraph('We always read together.', style_table_cell), Paragraph('拍手 ✅', style_table_cell)],
    [Paragraph('6', style_table_cell), Paragraph('Look! They are dancing!', style_table_cell), Paragraph('跺脚 ✅', style_table_cell)],
]
c1_table = Table(challenge1_data, colWidths=[12*mm, 85*mm, 30*mm])
c1_table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), PRIMARY),
    ('ROWBACKGROUNDS', (0, 1), (-1, -1), [white, BG_LIGHT]),
    ('BOX', (0, 0), (-1, -1), 0.5, BORDER_BLUE),
    ('INNERGRID', (0, 0), (-1, -1), 0.3, BORDER_BLUE),
    ('TOPPADDING', (0, 0), (-1, -1), 3),
    ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
    ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
]))
story.append(c1_table)
story.append(Spacer(1, 4*mm))

# 挑战2
story.append(Paragraph('挑战2：信号词分类（1分钟）', style_subsection))
story.append(Paragraph('把下面的词分成两组：every day / now / always / right now / often / look! / sometimes', style_body))
story.append(Spacer(1, 2*mm))

challenge2_data = [
    [Paragraph('一般现在时信号', style_table_header), Paragraph('现在进行时信号', style_table_header)],
    [Paragraph('every day', style_table_cell), Paragraph('now', style_table_cell)],
    [Paragraph('always', style_table_cell), Paragraph('right now', style_table_cell)],
    [Paragraph('often', style_table_cell), Paragraph('look!', style_table_cell)],
    [Paragraph('sometimes', style_table_cell), Paragraph('', style_table_cell)],
]
c2_table = Table(challenge2_data, colWidths=[65*mm, 65*mm])
c2_table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (0, 0), HexColor('#059669')),
    ('BACKGROUND', (1, 0), (1, 0), HexColor('#DC2626')),
    ('ROWBACKGROUNDS', (0, 1), (-1, -1), [white, BG_GREEN]),
    ('BOX', (0, 0), (-1, -1), 0.5, BORDER_BLUE),
    ('INNERGRID', (0, 0), (-1, -1), 0.3, BORDER_BLUE),
    ('TOPPADDING', (0, 0), (-1, -1), 3),
    ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
    ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
]))
story.append(c2_table)
story.append(Spacer(1, 4*mm))

# 挑战3
story.append(Paragraph('挑战3：创编 Challenge 🎤（2分钟）', style_subsection))
story.append(make_box([
    Paragraph('🎯 用这个模板，编自己的 chant：', style_tip),
    Paragraph('Every day, I ________!', style_chant),
    Paragraph('Right now, I am ________ing!', style_chant),
    Paragraph('示例：', style_tip),
    Paragraph('Every day, I PLAY with my DOG!', style_chant),
    Paragraph('Right now, I am PLAY-ing with my DOG!', style_chant),
    Paragraph('目标：自己编至少3组！大声唱出来！', style_tip),
], BG_YELLOW, BORDER_YELLOW))
story.append(Spacer(1, 6*mm))

# 家长指导
story.append(Paragraph('💡 家长指导提示', style_section))
story.append(make_box([
    Paragraph('<b>本次学习重点</b>', style_tip_title),
    Paragraph('1. 区分"每天做的习惯"和"正在做的动作"', style_tip),
    Paragraph('2. 认识信号词：every day / always / often vs now / right now', style_tip),
    Paragraph('3. 现在进行时 = be动词 + 动词ing（三件套缺一不可）', style_tip),
    Paragraph('', style_tip),
    Paragraph('<b>常见错误提醒</b>', style_tip_title),
    Paragraph('❌ I playing football. → ✅ I <b>am</b> playing football.（漏了be动词）', style_tip),
    Paragraph('❌ She play football every day. → ✅ She play<b>s</b> football every day.（三单忘加s）', style_tip),
    Paragraph('❌ He is play football now. → ✅ He is play<b>ing</b> football now.（ing没加）', style_tip),
    Paragraph('', style_tip),
    Paragraph('<b>日常练习建议</b>', style_tip_title),
    Paragraph('• 随时问："What are you doing right now?" → "I am reading!"', style_tip),
    Paragraph('• 看到孩子在做什么，用英语描述："You are reading a book!"', style_tip),
    Paragraph('• 把信号词写在便利贴上，贴在书桌旁', style_tip),
], BG_GREEN, BORDER_GREEN))
story.append(Spacer(1, 6*mm))

# 学习效果自评
story.append(Paragraph('📊 学习效果自评', style_section))
checklist = [
    '区分"一般现在时"和"现在进行时"的概念',
    '根据信号词判断时态',
    '正确说出 I/He/She/They 的现在进行时结构',
    'chant 出核心对比句型至少3遍',
    '自己创编至少3组 chant',
    '说出 always/often/sometimes/never 的频率顺序',
]
for i, item in enumerate(checklist):
    story.append(Paragraph(f'☐ {item}', style_body))

story.append(Spacer(1, 4*mm))
story.append(Paragraph('家长签字：__________  日期：__________', style_body))
story.append(Spacer(1, 8*mm))
story.append(Paragraph('下次预告：第2次推送将学习 Module 1 的 Wh-疑问句综合 chant（What/Where/When/Who/Why/How）', style_small))
story.append(Spacer(1, 4*mm))
story.append(HRFlowable(width="100%", thickness=0.5, color=BORDER_BLUE))
story.append(Spacer(1, 2*mm))
story.append(Paragraph('本材料由「美式英语韵律课堂-沪教版」技能生成 | 基于 Jazz Chants 教学法 | 适配沪教牛津版四年级上册', style_footer))

# ─── 生成 PDF ───
doc.build(story, onFirstPage=header_footer, onLaterPages=header_footer)
print(f"PDF generated: {output_path}")
