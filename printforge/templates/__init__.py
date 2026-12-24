"""
Templates package for PrintForge.
"""
from printforge.templates.base import BaseTemplate
from printforge.templates.lined import LinedTemplate
from printforge.templates.dotted import DottedTemplate
from printforge.templates.diary import DiaryTemplate
from printforge.templates.wordsearch import WordSearchTemplate

__all__ = [
    "BaseTemplate",
    "LinedTemplate",
    "DottedTemplate",
    "DiaryTemplate",
    "WordSearchTemplate",
]
