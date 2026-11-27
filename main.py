#!/usr/bin/env python3
"""
Copy line.txt contents to entry.txt in the output directory.

This module reads the emoji vacation entry from line.txt and writes it
to entry.txt in the specified output directory (MAKEFUN_OUTPUT_DIR env var).
"""

import os
from pathlib import Path

# Read line.txt from the directory containing this script
script_dir = Path(__file__).resolve().parent
line_path = script_dir / "line.txt"

# Get the content
content = line_path.read_text(encoding="utf-8")

# Determine output directory from environment, default to /output
output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)

# Write entry.txt to output directory
entry_path = output_dir / "entry.txt"
entry_path.write_text(content, encoding="utf-8")

# Set permissions to be readable by everyone (0644)
entry_path.chmod(0o644)