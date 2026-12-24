"""
Command-line interface for AWS Book Helper.
"""

import click
import sys
from printforge.geometry import PrintGeometry, TRIM_PRESETS
from printforge.config import load_config
from printforge.templates import LinedTemplate, DottedTemplate, DiaryTemplate, WordSearchTemplate

@click.group()
@click.version_option(version="1.0.0", prog_name="awsbookhelper")
def main():
    """AWS Book Helper: Print-ready PDF interior generator for books, planners, notebooks, and puzzles."""
    pass

@main.command()
def list_templates():
    """List available interior templates."""
    templates = {
        "lined": "Ruled notebook pages with configurable line spacing",
        "dotted": "Precision 5mm dot-grid notebook pages",
        "diary": "Structured daily planner with priorities and schedule",
        "wordsearch": "Word search puzzle book with diverse word banks and answer keys"
    }
    click.echo("Available AWS Book Helper Templates:")
    for name, desc in templates.items():
        click.echo(f"  {name:12} - {desc}")

@main.command()
def list_sizes():
    """List available trim size presets in inches."""
    click.echo("Available Trim Size Presets (inches):")
    for name, dims in TRIM_PRESETS.items():
        w_in = dims[0] / 72.0
        h_in = dims[1] / 72.0
        click.echo(f"  {name:10} - {w_in:.1f}\" x {h_in:.1f}\"")

@main.command()
@click.option("--template", type=click.Choice(["lined", "dotted", "diary", "wordsearch"]), help="Interior template name.")
@click.option("--size", type=click.Choice(list(TRIM_PRESETS.keys())), default="6x9", help="Trim size preset.")
@click.option("--pages", type=int, default=120, help="Total page count.")
@click.option("--bleed/--no-bleed", default=False, help="Enable 0.125 inch bleed.")
@click.option("-o", "--output", type=click.Path(), default="output.pdf", help="Output PDF file path.")
@click.option("--title", type=str, default="", help="Optional book title for title page.")
@click.option("--config", type=click.Path(exists=True), help="Path to YAML or JSON configuration file.")
def build(template, size, pages, bleed, output, title, config):
    """Build a print-ready PDF interior."""
    if config:
        try:
            cfg = load_config(config)
            template = cfg.get("template", template)
            size = cfg.get("size", size)
            pages = cfg.get("pages", pages)
            bleed = cfg.get("bleed", bleed)
            output = cfg.get("output", output)
            title = cfg.get("title", title)
        except Exception as e:
            click.echo(f"Error loading configuration: {e}", err=True)
            sys.exit(1)

    if not template:
        click.echo("Error: --template option (or config file) is required.", err=True)
        sys.exit(1)

    click.echo(f"Building '{template}' interior ({size}, {pages} pages, bleed={bleed}) -> {output}...")

    try:
        geometry = PrintGeometry(size_name=size, bleed=bleed, total_pages=pages)
        
        if template == "lined":
            tpl = LinedTemplate(geometry, title=title)
        elif template == "dotted":
            tpl = DottedTemplate(geometry, title=title)
        elif template == "diary":
            tpl = DiaryTemplate(geometry, title=title)
        elif template == "wordsearch":
            tpl = WordSearchTemplate(geometry, title=title, puzzle_count=max(1, pages // 10))
        else:
            raise ValueError(f"Unknown template: {template}")

        tpl.generate(output, pages=pages)
        click.echo(f"Successfully generated print-ready PDF: {output}")
    except Exception as e:
        click.echo(f"Error generating PDF: {e}", err=True)
        sys.exit(1)

if __name__ == "__main__":
    main()
