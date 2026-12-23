"""Omit optional scripts at build time, preserving Material's script order."""
import re


SCRIPT = re.compile(r'<script src="([^"]+)"></script>')


def on_post_page(output, **kwargs):
    if not output:
        return output
    classes = {c for group in re.findall(r'\bclass="([^"]+)"', output) for c in group.split()}
    math = 'arithmatex' in classes
    motion = '<table' in output or bool({'card-grid', 'md-top'} & classes)
    needed = {
        'mathjax.js': math,
        'tex-mml-chtml.js': math,
        'gsap.min.js': motion,
        'ScrollTrigger.min.js': motion,
        'extra.js': motion,
        'hero-scroll.js': 'df-below' in classes,
        'announcement-scroll.js': 'df-announce__scroll' in classes,
        'text-type.js': 'text-type' in classes,
        'party-quiz.js': 'quiz-list' in classes,
        'party-fill.js': 'fill-list' in classes,
    }

    def select(match):
        name = match[1].rsplit('/', 1)[-1]
        return match[0] if needed.get(name, True) else ''

    return SCRIPT.sub(select, output)
