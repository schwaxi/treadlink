#!/usr/bin/env python3
"""Regenerate components/web_server/include/index_html.h from web/index.html.

Usage:  python tools/gen_index_html.py
Run this after every change to index.html, then rebuild/flash the firmware.
"""
import gzip
from pathlib import Path

root = Path(__file__).resolve().parent.parent
src = root / "components" / "web_server" / "web" / "index.html"
dst = root / "components" / "web_server" / "include" / "index_html.h"

raw = src.read_bytes()
gz = gzip.compress(raw, compresslevel=9, mtime=0)

lines = []
for i in range(0, len(gz), 16):
    lines.append("    " + " ".join(f"0x{b:02x}," for b in gz[i:i + 16]))

dst.write_text(
    "#pragma once\n\n"
    f"// Gzip-compressed HTML ({len(raw)} bytes -> {len(gz)} bytes)\n"
    "static const unsigned char INDEX_HTML_GZ[] = {\n"
    + "\n".join(lines)
    + "\n};\n"
    "static const size_t INDEX_HTML_GZ_LEN = sizeof(INDEX_HTML_GZ);\n",
    newline="\n",
)
print(f"{dst.relative_to(root)}: {len(raw)} -> {len(gz)} bytes")
