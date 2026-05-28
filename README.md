# pdf-add-sticky
Add a note with a yellow background to the first page of a pdf

## pre-req

```
python -m pip install pymupdf
```

## Usage

```
./add_sticky.py in.pdf out.pdf "Read this first: submit by Friday 5pm."
```

optional tuning

```
./add_sticky.py in.pdf out.pdf "Longer note text..." --max-width 260 --font-size 12 --margin 18
```

override default 3cm drop

```
/add_sticky.py in.pdf out.pdf "Read this first." --drop-cm 1.5
```

### Batch script


#### Usage:
```
   ./batch_sticky.sh /path/to/pdfs "_STICKY" "Your note text here" [drop_cm]
```

#### Examples:
```
   ./batch_sticky.sh . "_reviewed" "Reviewed by Alice" 3
   ./batch_sticky.sh ./in "_note" "Submit by Friday" 1.5
```

## Generation

This code was first generated using GPT 5.2 with no reasoning effort via elm.edina.ac.uk on 28 May

```
create a python script to add a sticky note with a user-definable text content to the upper right corner of the first page of a pdf document. Ask any clarifying questions before producing any code
```

```
Before I write any code, I need a few details to avoid picking the wrong approach:

What kind of “sticky note” do you mean?

PDF comment/annotation (like Acrobat “Note” icon that pops up on click), or
Visible text box drawn onto the page (always visible, becomes part of the page content)?
Do you want the note to be editable in PDF viewers (move/edit/delete like an annotation), or is it fine if it’s “burned in” as static content?

Do you care about exact placement/margins?

e.g., “upper right with 10 pt margin from top and right”, and do you want it inside the page box even if the page has a crop/trim box?
Should the note size auto-fit the text, or do you want a fixed width/height with wrapping?

What PDF types must be supported?

“Normal” PDFs, or also rotated pages, scanned/image-only PDFs, encrypted PDFs, etc.?
CLI or function?

Do you want a command-line script like python add_note.py in.pdf out.pdf "text" (and optional args), or a reusable function/module?
Environment constraints

What OS (Windows/macOS/Linux) and what’s acceptable for dependencies (pure Python preferred, OK to use pikepdf, PyMuPDF, reportlab, etc.)?
Reply with your preferences (you can answer briefly, e.g., “annotation, editable, 10pt margins, auto-fit, CLI, Linux, ok with PyMuPDF”), and I’ll generate the script accordingly.
```

```
always visible, preferably yellow background; burned in is fine, whatever is least code; auto-fit; normal pdf; cli; linux, ok to use dependencies in fact preferable
```

```
Below is a minimal CLI script that “burns in” an always-visible sticky-note style box (yellow background + black text) into the upper-right corner of page 1. It auto-sizes to the text (with wrapping), and writes a new output PDF.

It uses PyMuPDF (fitz) because it keeps the code short and works well on Linux.
```

```
can it be tuned to drop the location vertically by say 3cm
```

```
please give a complete new script with that modification, with the default setting being a 3cm drop that can be overridden by adding the --drop-cm argument if a different drop is wanted
```

```
write a bash script to do this to all pdf in a directory, with the outputname being the same as the input name, with a user defined string appended to the output filename
```

