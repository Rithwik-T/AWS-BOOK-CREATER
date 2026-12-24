"""
Structured daily/office planner template for PrintForge.
"""

from reportlab.lib import colors
from reportlab.pdfgen import canvas
from reportlab.platypus import SimpleDocTemplate, PageBreak, Spacer
from reportlab.platypus.flowables import Flowable

from printforge.geometry import PrintGeometry
from printforge.templates.base import BaseTemplate, NumberedCanvas

class DiaryPageFlowable(Flowable):
    def __init__(self, width: float, height: float):
        super().__init__()
        self.width = width
        self.height = height

    def wrap(self, availWidth, availHeight):
        return self.width, self.height

    def draw(self):
        c = self.canv
        c.saveState()
        
        margin = 36.0
        w = self.width - (2 * margin)
        h = self.height - (2 * margin)
        
        # Outer box
        c.setStrokeColor(colors.HexColor("#333333"))
        c.setLineWidth(1.0)
        c.rect(margin, margin, w, h)
        
        # Header banner (Date / Day)
        header_h = 45
        c.line(margin, margin + h - header_h, margin + w, margin + h - header_h)
        
        c.setFont("Helvetica-Bold", 12)
        c.setFillColor(colors.HexColor("#222222"))
        c.drawString(margin + 12, margin + h - 28, "DATE: _______________________")
        c.drawString(margin + w - 180, margin + h - 28, "DAY: M T W T F S S")
        
        # Split body into left column (Priorities + Schedule) and right column (Notes / Task list)
        col_w = w * 0.55
        split_x = margin + col_w
        c.line(split_x, margin, split_x, margin + h - header_h)
        
        # Left Column: Top Priorities & Schedule
        # Top Priorities section
        prio_h = 100
        c.setFont("Helvetica-Bold", 10)
        c.drawString(margin + 12, margin + h - header_h - 20, "TOP 3 PRIORITIES")
        
        c.setLineWidth(0.5)
        c.setStrokeColor(colors.HexColor("#999999"))
        for i in range(3):
            box_y = margin + h - header_h - 45 - (i * 22)
            c.rect(margin + 12, box_y, 12, 12)
            c.line(margin + 32, box_y + 4, split_x - 15, box_y + 4)
            
        # Schedule section (8 AM - 6 PM)
        sched_top = margin + h - header_h - prio_h - 10
        c.setFont("Helvetica-Bold", 10)
        c.drawString(margin + 12, sched_top, "SCHEDULE (8:00 AM - 6:00 PM)")
        
        hours = ["8:00 AM", "9:00 AM", "10:00 AM", "11:00 AM", "12:00 PM", 
                 "1:00 PM", "2:00 PM", "3:00 PM", "4:00 PM", "5:00 PM", "6:00 PM"]
        
        row_h = (sched_top - margin - 20) / len(hours)
        for idx, hr in enumerate(hours):
            y_pos = sched_top - 20 - (idx * row_h)
            c.setFont("Helvetica", 8)
            c.setFillColor(colors.HexColor("#555555"))
            c.drawString(margin + 12, y_pos - 8, hr)
            c.line(margin + 60, y_pos - 4, split_x - 15, y_pos - 4)
            
        # Right Column: Notes & Brain Dump
        c.setFont("Helvetica-Bold", 10)
        c.setFillColor(colors.HexColor("#222222"))
        c.drawString(split_x + 12, margin + h - header_h - 20, "NOTES & BRAIN DUMP")
        
        # Horizontal lines for notes
        note_y = margin + h - header_h - 45
        while note_y > margin + 15:
            c.setStrokeColor(colors.HexColor("#D0D0D0"))
            c.line(split_x + 12, note_y, margin + w - 12, note_y)
            note_y -= 18
            
        c.restoreState()


class DiaryTemplate(BaseTemplate):
    def __init__(self, geometry: PrintGeometry, title: str = ""):
        super().__init__(geometry, title)

    def generate(self, output_path: str, pages: int) -> None:
        doc = SimpleDocTemplate(
            output_path,
            pagesize=(self.geometry.width, self.geometry.height),
            leftMargin=36,
            rightMargin=36,
            topMargin=36,
            bottomMargin=36
        )
        
        story = []
        if self.title:
            from reportlab.platypus import Paragraph
            from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
            styles = getSampleStyleSheet()
            title_style = ParagraphStyle(
                'BookTitle',
                parent=styles['Title'],
                fontName='Helvetica-Bold',
                fontSize=28,
                leading=34,
                textColor=colors.HexColor('#222222')
            )
            story.append(Spacer(1, 150))
            story.append(Paragraph(self.title, title_style))
            story.append(PageBreak())
            
        for p in range(pages):
            story.append(DiaryPageFlowable(self.geometry.width, self.geometry.height))
            if p < pages - 1:
                story.append(PageBreak())
                
        doc.build(story, canvasmaker=NumberedCanvas)
