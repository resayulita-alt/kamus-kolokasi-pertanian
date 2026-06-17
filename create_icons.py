#!/usr/bin/env python3
import subprocess
import os

# Create icon sizes
sizes = [192, 512]

for size in sizes:
    # Use rsvg-convert if available, otherwise create a simple colored square
    try:
        # Try to use ImageMagick or similar
        cmd = f'convert -size {size}x{size} -background "#2563eb" -fill white -gravity center -font Helvetica -pointsize {size//2} -annotate 0 "K" icon-{size}.png'
        subprocess.run(cmd, shell=True, check=True, cwd='/home/tika/kamus-kolokasi')
        print(f"Created icon-{size}.png")
    except:
        # Fallback: create a simple HTML file that can be screenshot
        print(f"Could not create icon-{size}.png automatically")
        print(f"Please create icons manually or use an online PWA icon generator")
