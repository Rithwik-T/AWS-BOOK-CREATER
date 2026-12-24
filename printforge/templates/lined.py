"""
Lined notebook template for PrintForge.
"""

from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.platypus import SimpleDocTemplate, PageBreak, Spacer
from reportlab.platypus.flowables import Flowable

from printforge.geometry import PrintGeometry
from printforge.templates.base import BaseTemplate, NumberedCanvas

class LinedPageFlowable(Flowable):
    def __init__(self, width: float, height: float, line_spacing: float, top_margin: float, bottom_margin: float):
        super().__init__()
        self.width = width
        self.height = height
        self.line_spacing = line_spacing
        self.top_margin = top_margin
        self.bottom_margin = bottom_margin

    def wrap(self, availWidth, availHeight):
        return self.width, self.height

    def draw(self):
        self.canv.saveState()
        self.canv.setStrokeColor(colors.HexColor("#D0D0D0"))
        self.canv.setLineWidth(0.5)
        
        y_start = self.height - self.top_margin
        y_end = self.bottom_margin
        
        current_y = y_start
        while current_y >= y_end:
            self.canv.line(self.canv._left_margin if hasattr(self.canv, '_left_margin') else 36, current_y, self.width - 36, current_y)
            current_y -= self.line_spacing
            
        self.canv.restoreState()


class LinedTemplate(BaseTemplate):
    def __init__(self, geometry: PrintGeometry, title: str = "", line_spacing_type: str = "college"):
        super().__init__(geometry, title)
        # college ruled ~ 9/32 inch (~7.14mm or 20pt), wide ruled ~ 11/32 inch (~8.7mm or 24.6pt)
        if line_spacing_type == "wide":
            self.line_spacing = 24.0
        else:
            self.line_spacing = 20.0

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
        
        # Title page if title provided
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
        
        # Generate lined pages
        # Available height per page
        usable_height = self.geometry.height - 72
        top_offset = 54
        bottom_offset = 54
        
        for p in range(pages):
            story.append(LinedPageFlowable(
                self.geometry.width,
                self.geometry.height,
                self.line_spacing,
                top_offset,
                bottom_offset
            ))
            if p < pages - 1:
                story.append(PageBreak())
                
        doc.build(story, canvasmaker=NumberedCanvas)
