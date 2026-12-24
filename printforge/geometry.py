"""
Geometry and bleed engine for PrintForge.
"""

from typing import Dict, Tuple

INCH = 72.0

TRIM_PRESETS: Dict[str, Tuple[float, float]] = {
    "5x8": (5.0 * INCH, 8.0 * INCH),
    "6x9": (6.0 * INCH, 9.0 * INCH),
    "8x10": (8.0 * INCH, 10.0 * INCH),
    "8.5x11": (8.5 * INCH, 11.0 * INCH),
}

def inches_to_points(inches: float) -> float:
    return inches * INCH

def mm_to_points(mm: float) -> float:
    return (mm / 25.4) * INCH

class PrintGeometry:
    def __init__(self, size_name: str = "6x9", bleed: bool = False, total_pages: int = 120, margin_inner: float = 0.6, margin_outer: float = 0.5, margin_top: float = 0.5, margin_bottom: float = 0.5):
        if size_name not in TRIM_PRESETS:
            raise ValueError(f"Unknown trim size '{size_name}'. Choose from {list(TRIM_PRESETS.keys())}")
        
        base_w, base_h = TRIM_PRESETS[size_name]
        self.bleed = bleed
        self.total_pages = total_pages
        
        # Bleed adds 0.125 inches (9 points) to top, bottom, outer
        bleed_amount = 9.0 if bleed else 0.0
        
        self.width = base_w + (2 * bleed_amount if bleed else 0)
        self.height = base_h + (2 * bleed_amount if bleed else 0)
        
        # Dynamic gutter based on page count if inner margin not explicitly customized
        if margin_inner == 0.6:
            if total_pages <= 150:
                self.gutter = inches_to_points(0.375)
            elif total_pages <= 300:
                self.gutter = inches_to_points(0.5)
            else:
                self.gutter = inches_to_points(0.625)
        else:
            self.gutter = inches_to_points(margin_inner)
            
        self.outer_margin = inches_to_points(margin_outer) + bleed_amount
        self.top_margin = inches_to_points(margin_top) + bleed_amount
        self.bottom_margin = inches_to_points(margin_bottom) + bleed_amount
        self.bleed_amount = bleed_amount
        self.base_width = base_w
        self.base_height = base_h

    def get_margins_for_page(self, page_num: int) -> Tuple[float, float, float, float]:
        """
        Returns (left, right, top, bottom) margins in points for a given 1-indexed page number.
        For recto (odd) pages, inside margin is on the left.
        For verso (even) pages, inside margin is on the right.
        """
        top = self.top_margin
        bottom = self.bottom_margin
        
        if page_num % 2 == 1:
            # Recto (odd) page: inside is left
            left = self.gutter + self.bleed_amount
            right = self.outer_margin
        else:
            # Verso (even) page: inside is right
            left = self.outer_margin
            right = self.gutter + self.bleed_amount
            
        return left, right, top, bottom
