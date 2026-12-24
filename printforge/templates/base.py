"""
Base template class for PrintForge PDF interiors.
"""

from abc import ABC, abstractmethod
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from printforge.geometry import PrintGeometry

class NumberedCanvas(canvas.Canvas):
    """
    Two-pass canvas to add professional running footers with accurate total page numbers,
    suppressing headers/footers on front matter or specific pages if desired.
    """
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_number(num_pages)
            super().showPage()
        super().save()

    def draw_page_number(self, page_count: int):
        self.saveState()
        self.setFont("Helvetica", 9)
        self.setFillColor(colors.HexColor("#666666"))
        
        # Suppress page number on page 1 (title/half-title page)
        if self._pageNumber > 1:
            page_text = str(self._pageNumber)
            # Center page number
            self.drawCentredString(self._pagesize[0] / 2.0, 36, page_text)
            
        self.restoreState()


class BaseTemplate(ABC):
    def __init__(self, geometry: PrintGeometry, title: str = ""):
        self.geometry = geometry
        self.title = title

    @abstractmethod
    def generate(self, output_path: str, pages: int) -> None:
        """Generate the PDF interior."""
        pass
