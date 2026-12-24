"""
Tests for PrintForge templates and PDF generation verification using pypdf.
"""

import os
import pytest
from pypdf import PdfReader

from printforge.geometry import PrintGeometry
from printforge.templates import LinedTemplate, DottedTemplate, DiaryTemplate, WordSearchTemplate

@pytest.fixture
def tmp_pdf(tmp_path):
    def _get_path(filename):
        return str(tmp_path / filename)
    return _get_path

def test_lined_template_generation(tmp_pdf):
    out_path = tmp_pdf("lined_test.pdf")
    geom = PrintGeometry(size_name="5x8", bleed=True, total_pages=10)
    tpl = LinedTemplate(geom, title="My Notebook")
    tpl.generate(out_path, pages=10)
    
    assert os.path.exists(out_path)
    assert os.path.getsize(out_path) > 0
    
    reader = PdfReader(out_path)
    # Title page + 10 notebook pages = 11 pages total
    assert len(reader.pages) == 11
    
    page = reader.pages[0]
    box = page.mediabox
    # Width and height should include bleed (5x8 + 0.25" bleed)
    expected_w = (5.0 * 72.0) + 18.0
    expected_h = (8.0 * 72.0) + 18.0
    assert float(page.mediabox.width) == expected_w
    assert float(page.mediabox.height) == expected_h

def test_dotted_template_generation(tmp_pdf):
    out_path = tmp_pdf("dotted_test.pdf")
    geom = PrintGeometry(size_name="6x9", bleed=False, total_pages=5)
    tpl = DottedTemplate(geom, title="Dot Grid Journal")
    tpl.generate(out_path, pages=5)
    
    assert os.path.exists(out_path)
    reader = PdfReader(out_path)
    assert len(reader.pages) == 6 # Title + 5 pages

def test_diary_template_generation(tmp_pdf):
    out_path = tmp_pdf("diary_test.pdf")
    geom = PrintGeometry(size_name="8.5x11", bleed=False, total_pages=3)
    tpl = DiaryTemplate(geom, title="Daily Planner")
    tpl.generate(out_path, pages=3)
    
    assert os.path.exists(out_path)
    reader = PdfReader(out_path)
    assert len(reader.pages) == 4 # Title + 3 pages

def test_wordsearch_template_generation(tmp_pdf):
    out_path = tmp_pdf("wordsearch_test.pdf")
    geom = PrintGeometry(size_name="8x10", bleed=True, total_pages=20)
    tpl = WordSearchTemplate(geom, title="Puzzle Book", puzzle_count=2)
    tpl.generate(out_path, pages=20)
    
    assert os.path.exists(out_path)
    reader = PdfReader(out_path)
    # 2 puzzles + title + answer key page(s)
    assert len(reader.pages) >= 3
