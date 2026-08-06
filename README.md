# Math 110: Linear Algebra

**UC Berkeley | Spring 2026**

Course materials for Math 110, based on *Linear Algebra Done Right* (4th edition) by Sheldon Axler.

---

## Overview

This repository contains exercise worksheets, lecture notes, and study materials for UC Berkeley's Math 110 course. The course covers core topics in linear algebra including vector spaces, linear maps, eigenvalues, and inner product spaces.

**Instructor:** TBD
**Office Hours:** TBD

---

## Repository Structure

```
math110/
├── discussion/                     # Discussion section materials
│   └── discussion-MM-DD.pdf
├── exam/                           # Exams and practice exams
│   └── practice-midterm.pdf
├── hw/                             # Homework assignments
│   ├── hw-N.pdf                    # Official homework PDFs
│   └── 110hw.html                  # Homework schedule (HTML)
├── lec/                            # Lecture notes
│   ├── week1/
│   │   └── week1-notes.pdf
│   └── lecture3/
│       ├── lecture3.pdf
│       └── latex/
│           └── lecture3.tex
├── quiz/                           # Quizzes, answers, and solutions
│   ├── quiz-N.pdf                  # Problem sheets
│   ├── quiz-N-answers.pdf          # Typed answers (from LaTeX)
│   ├── quiz-N-sol.pdf              # Official solutions
│   ├── quiz-N-scan.pdf             # Handwritten submissions
│   └── latex/
│       └── quiz-N-answers.tex      # LaTeX sources
├── readings/                       # Supplementary reading materials
│   └── Frenkel-Observer-Problem-in-Math.pdf
├── textbook/
│   ├── exercises/                  # Chapter exercise worksheets
│   │   ├── answer/                 # Solutions
│   │   └── psat/                   # Practice worksheets
│   ├── notes/                      # Personal study notes
│   └── README.md                   # Homework assignments
└── slc/                            # SLC review packets
```

---

## Chapter Progress

| Chapter | Topic | Exercises | Status |
|---------|-------|-----------|--------|
| 1A | R^n and C^n | 6 problems | Complete |
| 1B | Definition of Vector Space | 7 problems | Complete |
| 1C | Subspaces | 17 problems | Complete |
| 2A | Span and Linear Independence | 17 problems | Not Started |
| 2B | Bases | 8 problems | Not Started |
| 2C | Dimension | 15 problems | Not Started |
| 3A | Linear Maps | 10 problems | Not Started |
| 3B | Null Spaces and Ranges | 22 problems | Not Started |
| 3D | Invertibility and Isomorphisms | 17 problems | Not Started |
| 3C | Matrices | 12 problems | Not Started |
| 3F | Duality | 13 problems (+ 10 more) | Not Started |
| 4 | Polynomials | 5 problems | Not Started |
| 5A | Invariant Subspaces | 15 problems | Not Started |
| 5B | Eigenvectors and Upper-Triangular Matrices | TBD | Not Started |

---

## Building Documents

Compile LaTeX files using:

```bash
pdflatex <filename>.tex
```

For documents with cross-references, run twice:

```bash
pdflatex <filename>.tex && pdflatex <filename>.tex
```

---

## Resources

| Resource | Link |
|----------|------|
| Course Website | [math.berkeley.edu](https://math.berkeley.edu/courses/math-110) |
| Free Textbook | [linear.axler.net](https://linear.axler.net/) |
| Homework Assignments | [textbook/README.md](./textbook/README.md) |

---

## Acknowledgments

Course materials based on *Linear Algebra Done Right* by Sheldon Axler, available freely at [linear.axler.net](https://linear.axler.net/).
