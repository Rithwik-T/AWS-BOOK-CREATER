"""
Tests for print geometry and bleed engine.
"""

import pytest
from printforge.geometry import PrintGeometry, TRIM_PRESETS, inches_to_points

def test_trim_presets():
    assert "6x9" in TRIM_PRESETS
    w, h = TRIM_PRESETS["6x9"]
    assert w == 6.0 * 72.0
    assert h == 9.0 * 72.0

def test_geometry_without_bleed():
    geom = PrintGeometry(size_name="6x9", bleed=False, total_pages=100)
    assert geom.width == 6.0 * 72.0
    assert geom.height == 9.0 * 72.0
    assert geom.bleed_amount == 0.0

def test_geometry_with_bleed():
    geom = PrintGeometry(size_name="6x9", bleed=True, total_pages=100)
    # Bleed adds 0.125 inch (9 points) to top, bottom, outer
    # Width = base + 2*bleed (left and right bleed)
    expected_width = (6.0 * 72.0) + (2 * 9.0)
    expected_height = (9.0 * 72.0) + (2 * 9.0)
    assert geom.width == expected_width
    assert geom.height == expected_height
    assert geom.bleed_amount == 9.0

def test_dynamic_gutter():
    geom_small = PrintGeometry(size_name="6x9", total_pages=100)
    geom_medium = PrintGeometry(size_name="6x9", total_pages=200)
    geom_large = PrintGeometry(size_name="6x9", total_pages=400)
    
    assert geom_small.gutter == inches_to_points(0.375)
    assert geom_medium.gutter == inches_to_points(0.5)
    assert geom_large.gutter == inches_to_points(0.625)

def test_page_margins_alternating():
    geom = PrintGeometry(size_name="6x9", total_pages=100)
    left_odd, right_odd, top_odd, bottom_odd = geom.get_margins_for_page(1)
    left_even, right_even, top_even, bottom_even = geom.get_margins_for_page(2)
    
    # On odd page, gutter is on left
    assert left_odd == geom.gutter
    # On even page, gutter is on right
    assert right_even == geom.gutter
