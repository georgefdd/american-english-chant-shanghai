#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
美式英语韵律课堂 - PDF生成器
将chant内容转换为可打印的A4 PDF文件
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm, cm
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak,
    Table, TableStyle, KeepTogether
)
from reportlab.lib.colors import HexColor, black, white, grey
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
import os
import re
from datetime import datetime


class ChantPDFGenerator:
    """韵律课堂PDF生成器"""
    
    def __init__(self, output_path, student_info=None):
        """
        初始化PDF生成器
        
        Args:
            output_path: 输出PDF文件路径
            student_info: 学生信息字典 {grade, semester, unit, student_name}
        """
        self.output_path = output_path
        self.student_info = student_info or {}
        
        # 注册中文字体（使用系统字体）
        self._register_fonts()
        
        # 创建文档
        self.doc = SimpleDocTemplate(
            output_path,
            pagesize=A4,
            rightMargin=2*cm,
            leftMargin=2*cm,
            topMargin=2*cm,
            bottomMargin=2*cm
        )
        
        # 创建样式
        self.styles = self._create_styles()
        
        # 内容列表
        self.story = []
    
    def _register_fonts(self):
        """注册中文字体"""
        # 尝试使用系统中文字体
        font_paths = [
            '/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc',  # Linux
            '/System/Library/Fonts/PingFang.ttc',  # macOS
            'C:\\Windows\\Fonts\\msyh.ttc',  # Windows
        ]
        
        for font_path in font_paths:
            if os.path.exists(font_path):
                try:
                    pdfmetrics.registerFont(TTFont('ChineseFont', font_path))
                    self.chinese_font = 'ChineseFont'
                    return
                except:
                    continue
        
        # 如果找不到中文字体，使用默认字体
        self.chinese_font = 'Helvetica'
        print("警告：未找到中文字体，PDF中的中文可能显示不正常")
    
    def _create_styles(self):
        """创建PDF样式"""
        styles = getSampleStyleSheet()
        
        # 标题样式
        styles.add(ParagraphStyle(
            name='ChantTitle',
            fontName=self.chinese_font,
            fontSize=20,
            leading=24,
            alignment=TA_CENTER,
            spaceAfter=12,
            textColor=HexColor('#2C3E50'),
            bold=True
        ))
        
        # 副标题样式
        styles.add(ParagraphStyle(
            name='ChantSubtitle',
            fontName=self.chinese_font,
            fontSize=12,
            leading=16,
            alignment=TA_CENTER,
            spaceAfter=20,
            textColor=HexColor('#7F8C8D')
        ))
        
        # 章节标题样式
        styles.add(ParagraphStyle(
            name='SectionHeader',
            fontName=self.chinese_font,
            fontSize=16,
            leading=20,
            spaceBefore=20,
            spaceAfter=10,
            textColor=HexColor('#E74C3C'),
            bold=True
        ))
        
        # 正文样式
        styles.add(ParagraphStyle(
            name='ChantText',
            fontName=self.chinese_font,
            fontSize=14,
            leading=22,
            alignment=TA_LEFT,
            spaceAfter=6,
            textColor=HexColor('#2C3E50')
        ))
        
        # 节奏标注样式
        styles.add(ParagraphStyle(
            name='RhythmNote',
            fontName=self.chinese_font,
            fontSize=11,
            leading=16,
            alignment=TA_LEFT,
            spaceAfter=4,
            textColor=HexColor('#7F8C8D'),
            italic=True
        ))
        
        # 动作提示样式
        styles.add(ParagraphStyle(
            name='ActionNote',
            fontName=self.chinese_font,
            fontSize=11,
            leading=16,
            alignment=TA_LEFT,
            spaceAfter=4,
            textColor=HexColor('#16A085'),
            bold=True
        ))
        
        # 中文翻译样式
        styles.add(ParagraphStyle(
            name='ChineseTranslation',
            fontName=self.chinese_font,
            fontSize=12,
            leading=18,
            alignment=TA_LEFT,
            spaceAfter=8,
            textColor=HexColor('#34495E'),
            leftIndent=20
        ))
        
        # 提示框样式
        styles.add(ParagraphStyle(
            name='TipBox',
            fontName=self.chinese_font,
            fontSize=11,
            leading=16,
            alignment=TA_JUSTIFY,
            spaceAfter=10,
            textColor=HexColor('#2C3E50'),
            leftIndent=10,
            rightIndent=10,
            backColor=HexColor('#ECF0F1'),
            borderPadding=10
        ))
        
        # 页脚样式
        styles.add(ParagraphStyle(
            name='Footer',
            fontName=self.chinese_font,
            fontSize=9,
            leading=12,
            alignment=TA_CENTER,
            textColor=HexColor('#95A5A6')
        ))
        
        return styles
    
    def add_title(self, title, subtitle=None):
        """添加标题"""
        self.story.append(Paragraph(title, self.styles['ChantTitle']))
        if subtitle:
            self.story.append(Paragraph(subtitle, self.styles['ChantSubtitle']))
        self.story.append(Spacer(1, 10*mm))
    
    def add_student_info(self):
        """添加学生信息"""
        if not self.student_info:
            return
        
        info_text = f"""
        <b>学生：</b>{self.student_info.get('student_name', '___')}<br/>
        <b>年级：</b>{self.student_info.get('grade', '___')}年级 
        <b>学期：</b>{self.student_info.get('semester', '___')}<br/>
        <b>单元：</b>{self.student_info.get('unit', '___')}<br/>
        <b>日期：</b>{datetime.now().strftime('%Y年%m月%d日')}
        """
        
        self.story.append(Paragraph(info_text, self.styles['ChantText']))
        self.story.append(Spacer(1, 8*mm))
    
    def add_section(self, title, content_lines):
        """添加章节"""
        self.story.append(Paragraph(title, self.styles['SectionHeader']))
        
        for line in content_lines:
            # 判断行类型
            if line.startswith('（') and '）' in line[:10]:
                # 动作提示行
                self.story.append(Paragraph(line, self.styles['ActionNote']))
            elif line.strip().startswith('→'):
                # 节奏/指示行
                self.story.append(Paragraph(line, self.styles['RhythmNote']))
            elif re.match(r'^[\u4e00-\u9fa5]', line):
                # 中文翻译行
                self.story.append(Paragraph(line, self.styles['ChineseTranslation']))
            else:
                # 普通chant行
                self.story.append(Paragraph(line, self.styles['ChantText']))
        
        self.story.append(Spacer(1, 5*mm))
    
    def add_tip_box(self, title, content):
        """添加提示框"""
        tip_content = f"<b>{title}</b><br/>{content}"
        self.story.append(Paragraph(tip_content, self.styles['TipBox']))
        self.story.append(Spacer(1, 5*mm))
    
    def add_separator(self):
        """添加分隔线"""
        self.story.append(Spacer(1, 5*mm))
        separator = Table([['']],colWidths=[170*mm])
        separator.setStyle(TableStyle([
            ('LINEABOVE', (0,0), (-1,0), 1, colors.grey),
        ]))
        self.story.append(separator)
        self.story.append(Spacer(1, 5*mm))
    
    def add_page_break(self):
        """添加分页"""
        self.story.append(PageBreak())
    
    def generate(self):
        """生成PDF"""
        self.doc.build(self.story)
        print(f"PDF已生成：{self.output_path}")


def create_sample_pdf():
    """创建示例PDF"""
    
    student_info = {
        'student_name': 'Anthony',
        'grade': '三',
        'semester': '上学期',
        'unit': 'Module 3 Unit 1 - Places and activities'
    }
    
    pdf_gen = ChantPDFGenerator(
        'chant_sample_grade3_module3.pdf',
        student_info
    )
    
    # 标题
    pdf_gen.add_title(
        '🎵 美式英语韵律课堂',
        'There Be 句型专项练习'
    )
    
    # 学生信息
    pdf_gen.add_student_info()
    
    pdf_gen.add_separator()
    
    # 第一部分
    pdf_gen.add_section(
        '【第一部分】热身复习（3分钟）',
        [
            '回顾上次 Chant：方位介词',
            '（拍手）IN the box! （跺脚）ON the desk!',
            '（拍腿）UNDER the chair! （响指）NEAR the wall!',
            '→ 快速读3遍，越来越快！',
            '',
            '词汇闪卡',
            '（拍手）classroom （拍手）desk',
            '（拍手）chair （拍手）blackboard',
            '（拍手）window （拍手）door',
            '（拍手）book （拍手）pen'
        ]
    )
    
    pdf_gen.add_page_break()
    
    # 第二部分
    pdf_gen.add_section(
        '【第二部分】核心语法 Chant（8分钟）',
        [
            '🎵 There Be Chant：《教室里有什么？》',
            '节奏：4/4拍 | 速度：♩=88（中速）',
            '',
            '第一段：单数 - There is',
            '（拍手）There IS |（拍手）a CLOCK |',
            '（拍手）on the WALL |（跺脚）Yes, there IS!',
            '',
            '（拍手）There IS |（拍手）a MAP |',
            '（拍手）behind the DOOR |（跺脚）Yes, there IS!',
            '',
            '（拍手）There IS |（拍手）a BOOK |',
            '（拍手）on the DESK |（跺脚）Yes, there IS!',
            '→ 重复一遍，全体合拍！',
            '',
            '第二段：复数 - There are',
            '（跺脚）There ARE |（跺脚）some BOOKS |',
            '（跺脚）on the SHELF |（拍手）Yes, there ARE!',
            '',
            '（跺脚）There ARE |（跺脚）three PENS |',
            '（跺脚）in the BOX |（拍手）Yes, there ARE!',
            '',
            '（跺脚）There ARE |（跺脚）many CHAIRS |',
            '（跺脚）in the ROOM |（拍手）Yes, there ARE!',
            '→ 重复一遍，全体合拍！'
        ]
    )
    
    pdf_gen.add_tip_box(
        '🎯 There be 句型口诀：',
        'There is 单数不可数，<br/>'
        'There are 复数来相助。<br/>'
        '就近原则要记住，<br/>'
        'is/are 看后面名词语！'
    )
    
    pdf_gen.add_page_break()
    
    # 第三部分
    pdf_gen.add_section(
        '【第三部分】词汇 Chant（5分钟）',
        [
            '🎵 Classroom Chant：《教室里的东西》',
            '节奏：4/4拍 | 速度：♩=88',
            '',
            '（拍手）DESK! （拍手）CHAIR!',
            '（拍手）Where are THEY? （跺脚）Over THERE!',
            '',
            '（拍手）BOOK! （拍手）PEN!',
            '（拍手）Open THEM! （跺脚）Let\'s BEGIN!',
            '',
            '（拍手）WINDOW! （拍手）DOOR!',
            '（拍手）Close THEM! （跺脚）No MORE!',
            '',
            '（拍手）BLACK-board! （拍手）MAP!',
            '（拍手）Look at THEM! （跺脚）Clap! Clap! Clap!',
            '→ 加速一遍！'
        ]
    )
    
    pdf_gen.add_tip_box(
        '💡 动作提示',
        '唱到每个物品时，用手指向教室里的实物！'
    )
    
    pdf_gen.add_page_break()
    
    # 第四部分
    pdf_gen.add_section(
        '【第四部分】趣味挑战（4分钟）',
        [
            '挑战1：填空练习',
            '跟着节奏，填入正确的词：',
            '',
            '（拍手）There ___ a cat under the desk.',
            '（跺脚）There ___ three books on the chair.',
            '（拍手）There ___ some water in the bottle.',
            '（跺脚）There ___ many students in the classroom.',
            '',
            '答案：is / are / is / are',
            '',
            '挑战2：亲子互动',
            '家长问，孩子答：',
            '👨‍👩‍👧 家长：Is there a clock in your classroom?',
            '🧒 孩子：Yes, there is! / No, there isn\'t!',
            '',
            '👨‍👩‍👧 家长：Are there any books on your desk?',
            '🧒 孩子：Yes, there are! / No, there aren\'t!',
            '→ 换不同的物品练习5次！'
        ]
    )
    
    pdf_gen.add_tip_box(
        '💡 家长指导提示',
        '<b>1. 节奏优先：</b>先让孩子跟着拍手打节奏，再加入歌词<br/>'
        '<b>2. 动作配合：</b>每个重拍都要有动作（拍手/跺脚），帮助记忆<br/>'
        '<b>3. 循序渐进：</b>第一遍慢速跟读，第二遍正常速度，第三遍挑战加速<br/>'
        '<b>4. 鼓励创造：</b>让孩子自己改编chant，替换词汇<br/>'
        '<b>5. 每日复习：</b>下次学习前，先花2分钟回顾这次的chant'
    )
    
    # 生成PDF
    pdf_gen.generate()
    
    return 'chant_sample_grade3_module3.pdf'


if __name__ == '__main__':
    # 生成示例PDF
    pdf_path = create_sample_pdf()
    print(f"示例PDF已生成：{pdf_path}")
