#!/usr/bin/env python3
from PIL import Image, ImageDraw, ImageFont
import os

def create_icon(size, filename):
    # Create a new image with red/yellow gradient
    img = Image.new('RGB', (size, size))
    draw = ImageDraw.Draw(img)
    
    # Create gradient background (red to yellow)
    for y in range(size):
        # Red at top, yellow at bottom
        r = 255
        g = int(200 * (y / size)) + 55  # 200-255
        b = 0
        draw.line([(0, y), (size, y)], fill=(r, g, b))
    
    # Draw rounded rectangle
    draw.rounded_rectangle([0, 0, size-1, size-1], radius=size//5, fill=None, outline='white', width=size//50)
    
    # Try to use a font
    try:
        font_size = size // 2
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", font_size)
    except:
        font = ImageFont.load_default()
    
    # Draw the letter "K" for Kolokasi
    text = "K"
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    
    x = (size - text_width) // 2
    y = (size - text_height) // 2 - size // 10
    
    # Draw shadow
    draw.text((x+3, y+3), text, fill=(200, 150, 0), font=font)
    # Draw main text
    draw.text((x, y), text, fill='white', font=font)
    
    # Draw a small book emoji below
    try:
        emoji_font_size = size // 4
        emoji_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", emoji_font_size)
    except:
        emoji_font = font
    
    emoji = "📚"
    bbox = draw.textbbox((0, 0), emoji, font=emoji_font)
    emoji_width = bbox[2] - bbox[0]
    
    x = (size - emoji_width) // 2
    y = size - size // 3
    
    draw.text((x, y), emoji, fill='white', font=emoji_font)
    
    # Save the image
    img.save(filename, 'PNG')
    print(f"Created {filename}")

# Create icons
create_icon(192, '/home/tika/kamus-kolokasi/icon-192.png')
create_icon(512, '/home/tika/kamus-kolokasi/icon-512.png')

print("New icons created successfully!")
