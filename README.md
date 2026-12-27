# Math 110 · Linear algebra

Personal Berkeley study materials organized around Sheldon Axler’s [*Linear Algebra Done Right*, fourth edition](https://linear.axler.net/). Course files and assignment lists are from past semesters.

## Restart a proof from memory

[Section notes, 1A–3F](textbook/notes/README.md) · [Socratic tutor prompt](TUTOR.md) · [Historical reading list](textbook/README.md)

Start with a blank page. If you can solve a problem and say where the hypotheses mattered, skip the rereading. Open the corresponding notes when you hit a gap.

| Time | What to try |
| --- | --- |
| 5 minutes | Give two lines in the plane whose union fails closure under addition. Explain the exact condition under which a union works. [1C](textbook/notes/notes-1c.pdf) |
| 5 minutes | Starting with a basis of a subspace, construct a complement. Where does uniqueness come from? [2B](textbook/notes/notes-2b.pdf) |
| 10 minutes | If the images of a list form a basis under an endomorphism, what can you recover about its inputs? [3D](textbook/notes/notes-3d.pdf) |

For a guided session, copy [the prompt](TUTOR.md) into a chat and name a section or paste your attempted proof. In a repository-aware assistant, ask “Quiz me on 3B” or “Check my proof, one question at a time.” Revisit the first missed step two days later.

## Collection

[Homework](hw/) · [Lecture notes](lec/) · [Exercises](textbook/exercises/) · [SLC review packets](slc/) · [Supporting files](assets/) · [Berkeley Math 110](https://math.berkeley.edu/courses/math-110)

## Rebuild the notes

Open the checked-in PDFs directly or edit the [LaTeX sources](textbook/notes/latex/). The builder uses Python 3.9+ and pdfLaTeX with packages including TikZ, tcolorbox and the AMS collection. Run either command from the repository root.

~~~
python3 scripts/build_notes.py 3b 3f
python3 scripts/build_notes.py
~~~

The first command builds two sections. The second builds every section. Each source compiles twice in a temporary directory. A failed compilation leaves the existing PDFs intact. The published copies live one level above the sources in [textbook/notes](textbook/notes/).
