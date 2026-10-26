"""Render a local SVG to PNG with declared Python dependencies."""
from pathlib import Path

def render(svg, png):
    try:
        from svglib.svglib import svg2rlg
        from reportlab.graphics import renderPDF
        import fitz
    except ImportError as exc:
        raise RuntimeError('Missing renderer dependency; install scripts/requirements.txt. Keep SVG and report the missing PNG; do not switch to image generation.') from exc
    drawing=svg2rlg(str(svg))
    if drawing is None:
        raise ValueError('SVG could not be parsed')
    with fitz.open(stream=renderPDF.drawToString(drawing),filetype='pdf') as doc:
        doc[0].get_pixmap(alpha=False).save(str(png))

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument('svg',type=Path);p.add_argument('png',type=Path)
    args=p.parse_args()
    if args.png.exists():
        p.error('Output exists; choose a new versioned PNG path')
    render(args.svg,args.png)
