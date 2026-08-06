#!/usr/bin/env python3
"""
LaTeX compilation hook for Claude Code.
Automatically compiles .tex files with pdflatex and cleans up intermediate files.
"""
import json
import sys
import subprocess
import os

try:
    # Read hook input from stdin
    data = json.load(sys.stdin)
    file_path = data.get('tool_input', {}).get('file_path', '')

    # Only process .tex files
    if not file_path.endswith('.tex'):
        sys.exit(0)

    # Get the directory containing the .tex file
    tex_dir = os.path.dirname(file_path) or '.'
    tex_file = os.path.basename(file_path)

    # Compile with pdflatex (run twice for references)
    try:
        result = subprocess.run(
            ['pdflatex', '-interaction=nonstopmode', tex_file],
            capture_output=True,
            timeout=60,
            text=True,
            cwd=tex_dir
        )
    except FileNotFoundError:
        print('pdflatex not found', file=sys.stderr)
        sys.exit(1)

    # Clean up intermediate files
    base_name = os.path.splitext(tex_file)[0]
    intermediate_extensions = ['.aux', '.log', '.out', '.toc', '.synctex.gz', '.fdb_latexmk', '.fls', '.nav', '.snm', '.vrb']

    for ext in intermediate_extensions:
        clean_file = os.path.join(tex_dir, base_name + ext)
        if os.path.exists(clean_file):
            os.remove(clean_file)

    # Check if PDF was created
    pdf_path = os.path.join(tex_dir, base_name + '.pdf')
    if os.path.exists(pdf_path):
        print(f'Compiled {tex_file} -> {base_name}.pdf')
    else:
        print(f'Compilation may have failed for {tex_file}', file=sys.stderr)
        sys.exit(1)

except Exception as e:
    print(f'Hook error: {e}', file=sys.stderr)
    sys.exit(1)
