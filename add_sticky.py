#!/usr/bin/env python3
import argparse
import textwrap
import fitz  # PyMuPDF


def add_sticky_note_upper_right(
    in_pdf: str,
    out_pdf: str,
    text: str,
    margin: float = 12.0,          # points
    padding: float = 6.0,          # points inside the note
    max_width: float = 220.0,      # points: wrapping width cap
    fontname: str = "helv",        # built-in Helvetica
    fontsize: float = 11.0,
    drop_cm: float = 3.0,          # DEFAULT: drop down 3 cm
):
    doc = fitz.open(in_pdf)
    if doc.page_count < 1:
        raise SystemExit("Input PDF has no pages.")

    page = doc[0]
    pr = page.rect  # page coordinate space (top-left origin in PyMuPDF)

    # Convert cm to PDF points
    drop_pt = drop_cm * 72.0 / 2.54

    # Choose a max note width relative to page (avoid giant box on small pages).
    note_max_w = min(max_width, pr.width * 0.45)

    # --- Wrap text to fit approx into note_max_w ---
    avg_char_w = 0.55 * fontsize
    max_chars = max(10, int((note_max_w - 2 * padding) / avg_char_w))
    lines = textwrap.wrap(text, width=max_chars) or [""]

    # Measure each line width precisely using PyMuPDF.
    line_widths = [
        fitz.get_text_length(line, fontname=fontname, fontsize=fontsize) for line in lines
    ]
    text_w = max(line_widths) if line_widths else 0.0
    line_h = fontsize * 1.25
    text_h = line_h * len(lines)

    note_w = min(note_max_w, text_w + 2 * padding)
    note_h = text_h + 2 * padding

    # Position: upper right with margin, plus downward drop
    x1 = pr.x1 - margin
    y0 = pr.y0 + margin + drop_pt
    x0 = x1 - note_w
    y1 = y0 + note_h
    note_rect = fitz.Rect(x0, y0, x1, y1)

    # Draw yellow rectangle (sticky note)
    page.draw_rect(
        note_rect,
        color=(0, 0, 0),          # border black
        fill=(1.0, 1.0, 0.60),    # light yellow
        width=0.8,
    )

    # Insert wrapped text line-by-line
    tx = note_rect.x0 + padding
    ty = note_rect.y0 + padding + fontsize
    for line in lines:
        page.insert_text(
            fitz.Point(tx, ty),
            line,
            fontname=fontname,
            fontsize=fontsize,
            color=(0, 0, 0),
        )
        ty += line_h

    doc.save(out_pdf)
    doc.close()


def main():
    ap = argparse.ArgumentParser(
        description="Burn-in an always-visible sticky note (yellow box) in the upper-right of page 1."
    )
    ap.add_argument("input_pdf", help="Input PDF path")
    ap.add_argument("output_pdf", help="Output PDF path")
    ap.add_argument("text", help='Sticky note text (quote it in the shell, e.g. "Hello")')

    ap.add_argument("--margin", type=float, default=12.0,
                    help="Margin from top/right in points (default: 12)")
    ap.add_argument("--padding", type=float, default=6.0,
                    help="Padding inside note in points (default: 6)")
    ap.add_argument("--max-width", type=float, default=220.0,
                    help="Max note width in points (default: 220)")
    ap.add_argument("--font-size", type=float, default=11.0,
                    help="Font size in points (default: 11)")

    # Default is 3 cm; user can override with --drop-cm
    ap.add_argument("--drop-cm", type=float, default=3.0,
                    help="Drop the note down from the top by this many cm (default: 3)")

    args = ap.parse_args()

    add_sticky_note_upper_right(
        args.input_pdf,
        args.output_pdf,
        args.text,
        margin=args.margin,
        padding=args.padding,
        max_width=args.max_width,
        fontsize=args.font_size,
        drop_cm=args.drop_cm,
    )


if __name__ == "__main__":
    main()
