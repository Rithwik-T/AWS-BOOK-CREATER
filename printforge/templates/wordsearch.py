"""
Word search puzzle generator and template for AWS Book Helper (PrintForge).
"""

import random
from typing import List, Tuple, Dict, Any
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, PageBreak, Spacer, Paragraph, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

from printforge.geometry import PrintGeometry
from printforge.templates.base import BaseTemplate, NumberedCanvas

THEMED_WORD_BANKS = [
    ["PYTHON", "CODE", "DEVELOPER", "ALGORITHM", "FUNCTION", "VARIABLE", "STRING", "CLASSES", "MODULES", "OBJECT"],
    ["NOTEBOOK", "PLANNER", "JOURNAL", "PAPER", "PENCIL", "DESIGN", "LAYOUT", "MARGIN", "BLEED", "COVER"],
    ["PUZZLE", "SEARCH", "GRID", "WORDS", "FIND", "SOLVE", "BRAIN", "LOGIC", "MATRIX", "KEY"],
    ["GALAXY", "PLANET", "STARS", "ORBIT", "COMET", "NEBULA", "GRAVITY", "ROCKET", "COSMOS", "SOLAR"],
    ["FOREST", "RIVER", "MOUNTAIN", "OCEAN", "VALLEY", "DESERT", "CANYON", "GLACIER", "MEADOW", "ISLAND"],
    ["SCIENCE", "PHYSICS", "CHEMISTRY", "BIOLOGY", "ATOM", "ENERGY", "QUANTUM", "MAGNET", "PROTON", "REACTOR"],
    ["ARCHITECT", "BUILDING", "BRIDGE", "TOWER", "COLUMNS", "STADIUM", "FACADE", "DESIGN", "STATION", "CASTLE"],
    ["MELODY", "RHYTHM", "HARMONY", "CHORD", "GUITAR", "PIANO", "CONCERT", "SONG", "TEMPO", "SING"],
    ["AUTUMN", "WINTER", "SPRING", "SUMMER", "BREEZE", "SUNSHINE", "THUNDER", "RAINBOW", "SNOWFLAKE", "STORM"],
    ["CHAPTER", "AUTHOR", "READER", "LIBRARY", "NOVEL", "STORY", "POETRY", "THESIS", "PROSE", "DRAFT"]
]

class WordSearchGenerator:
    def __init__(self, words: List[str], size: int = 12):
        self.words = [w.upper().strip() for w in words if len(w.strip()) <= size]
        self.size = size

    def generate_grid(self) -> Tuple[List[List[str]], Dict[str, Tuple[int, int, str]]]:
        grid = [["" for _ in range(self.size)] for _ in range(self.size)]
        placements = {}
        
        directions = [
            (0, 1),   # Right
            (1, 0),   # Down
            (1, 1),   # Diagonal Down-Right
            (-1, 1),  # Diagonal Up-Right
            (0, -1),  # Left
            (-1, 0),  # Up
        ]
        
        for word in sorted(self.words, key=len, reverse=True):
            placed = False
            attempts = 0
            while not placed and attempts < 150:
                attempts += 1
                dir_r, dir_c = random.choice(directions)
                row = random.randint(0, self.size - 1)
                col = random.randint(0, self.size - 1)
                
                end_r = row + dir_r * (len(word) - 1)
                end_c = col + dir_c * (len(word) - 1)
                
                if 0 <= end_r < self.size and 0 <= end_c < self.size:
                    fit = True
                    for i, char in enumerate(word):
                        r = row + dir_r * i
                        c = col + dir_c * i
                        existing = grid[r][c]
                        if existing != "" and existing != char:
                            fit = False
                            break
                    
                    if fit:
                        for i, char in enumerate(word):
                            r = row + dir_r * i
                            c = col + dir_c * i
                            grid[r][c] = char
                        placements[word] = (row, col, f"{dir_r},{dir_c}")
                        placed = True
                        
        letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        for r in range(self.size):
            for c in range(self.size):
                if grid[r][c] == "":
                    grid[r][c] = random.choice(letters)
                    
        return grid, placements


class WordSearchTemplate(BaseTemplate):
    def __init__(self, geometry: PrintGeometry, title: str = "", custom_word_lists: List[List[str]] = None, puzzle_count: int = 10):
        super().__init__(geometry, title)
        # Shuffle or provide diverse word lists so they don't repeat monotonously
        banks = list(THEMED_WORD_BANKS)
        random.shuffle(banks)
        self.word_lists = custom_word_lists or banks
        self.puzzle_count = puzzle_count

    def generate(self, output_path: str, pages: int) -> None:
        doc = SimpleDocTemplate(
            output_path,
            pagesize=(self.geometry.width, self.geometry.height),
            leftMargin=36,
            rightMargin=36,
            topMargin=36,
            bottomMargin=36
        )
        
        styles = getSampleStyleSheet()
        title_style = ParagraphStyle(
            'PuzzleTitle',
            parent=styles['Heading1'],
            fontName='Helvetica-Bold',
            fontSize=20,
            leading=24,
            alignment=1,
            textColor=colors.HexColor('#1E293B')
        )
        sub_style = ParagraphStyle(
            'PuzzleSub',
            parent=styles['Normal'],
            fontName='Helvetica',
            fontSize=11,
            leading=14,
            alignment=1,
            textColor=colors.HexColor('#64748B')
        )
        word_list_style = ParagraphStyle(
            'WordList',
            parent=styles['Normal'],
            fontName='Helvetica-Bold',
            fontSize=10,
            leading=14,
            alignment=0,
            textColor=colors.HexColor('#334155')
        )

        story = []
        if self.title:
            book_title_style = ParagraphStyle(
                'BookTitle',
                parent=styles['Title'],
                fontName='Helvetica-Bold',
                fontSize=28,
                leading=34,
                textColor=colors.HexColor('#0F172A')
            )
            story.append(Spacer(1, 150))
            story.append(Paragraph(self.title, book_title_style))
            story.append(PageBreak())

        generated_puzzles = []

        for p_idx in range(self.puzzle_count):
            words = self.word_lists[p_idx % len(self.word_lists)]
            generator = WordSearchGenerator(words, size=12)
            grid, placements = generator.generate_grid()
            generated_puzzles.append((p_idx + 1, grid, words, placements))

            story.append(Paragraph(f"PUZZLE {p_idx + 1}", title_style))
            story.append(Spacer(1, 10))
            story.append(Paragraph("Find the hidden words in the grid below.", sub_style))
            story.append(Spacer(1, 15))

            table_data = []
            for row in grid:
                table_data.append([str(cell) for cell in row])

            t = Table(table_data, colWidths=[24]*12, rowHeights=[24]*12)
            t.setStyle(TableStyle([
                ('ALIGN', (0,0), (-1,-1), 'CENTER'),
                ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
                ('FONTNAME', (0,0), (-1,-1), 'Helvetica-Bold'),
                ('FONTSIZE', (0,0), (-1,-1), 12),
                ('TEXTCOLOR', (0,0), (-1,-1), colors.HexColor('#0F172A')),
                ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E1')),
                ('BOX', (0,0), (-1,-1), 1.0, colors.HexColor('#1E293B')),
            ]))
            story.append(t)
            story.append(Spacer(1, 20))

            words_text = "   ".join(words)
            story.append(Paragraph("<b>WORDS TO FIND:</b>", word_list_style))
            story.append(Spacer(1, 5))
            story.append(Paragraph(words_text, sub_style))
            
            if p_idx < self.puzzle_count - 1:
                story.append(PageBreak())

        story.append(PageBreak())
        story.append(Paragraph("ANSWER KEY", title_style))
        story.append(Spacer(1, 15))

        for p_num, grid, words, placements in generated_puzzles:
            story.append(Paragraph(f"<b>Puzzle {p_num} Answers</b>", word_list_style))
            story.append(Spacer(1, 4))
            ans_summary = ", ".join([f"{w} ({pos[0]},{pos[1]})" for w, pos in placements.items()])
            story.append(Paragraph(ans_summary, sub_style))
            story.append(Spacer(1, 10))

        doc.build(story, canvasmaker=NumberedCanvas)
