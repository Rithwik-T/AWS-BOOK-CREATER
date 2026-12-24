"""
Precision dot-grid template for PrintForge.
"""

from reportlab.lib import colors
from reportlab.pdfgen import canvas
from reportlab.platypus import SimpleDocTemplate, PageBreak, Spacer
from reportlab.platypus.flowables import Flowable

from printforge.geometry import PrintGeometry
from printforge.templates.base import BaseTemplate, NumberedCanvas

class DottedPageFlowable(Flowable):
    def __init__(self, width: float, height: float, dot_spacing_mm: float = 5.0, margin: float = 36.0):
        super().__init__()
        self.width = width
        self.height = height
        # 5mm in points = (5 / 25.4) * 72 ≈ 14.17 points
        self.dot_spacing = (dot_spacing_mm / 25.4) * 72.0
        self.margin = margin

    def wrap(self, availWidth, availHeight):
        return self.width, self.height

    def draw(self):
        self.canv.saveState()
        self.canv.setFillColor(colors.HexColor("#C0C0C0"))
        
        start_x = self.margin
        end_x = self.width - self.margin
        start_y = self.margin
        end_y = self.height - self.margin
        
        y = start_y
        while y <= end_y:
            x = start_x
            while x <= end_x:
                self.canv.circle(x, y, 0.75, stroke=0, fill=1)
                x += self.dot_spacing
            y += self.dot_spacing
            
        self.canv.restoreState()


class DottedTemplate(BaseTemplate):
    def __init__(self, geometry: PrintGeometry, title: str = "", dot_spacing_mm: float = 5.0):
        super().__init__(geometry, title)
        self.dot_spacing_mm = dot_spacing_mm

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
            story.append(DottedPageFlowable(
                self.geometry.width,
                self.geometry.height,
                self.dot_spacing_mm,
                margin=36.0
            ))
            if p < pages - 1:
                story.append(PageBreak())
                
        doc.build(story, canvasmaker=NumberedCanvas)
