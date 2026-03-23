"""Generate Chrome Web Store listing assets for Midnight Schnauzer theme."""

from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math
import os

# Theme colors
CHARCOAL = (26, 26, 26)
DARK = (37, 37, 37)
STEEL_BLUE = (122, 139, 154)
LIGHT = (232, 232, 236)


def draw_mini_schnauzer(draw, cx, cy, scale=1.0):
    """Draw a small geometric schnauzer icon using the theme palette."""
    s = scale

    c_dark = (40, 44, 50)
    c_med = (70, 78, 88)
    c_med_light = (85, 95, 108)
    c_light = (100, 112, 126)
    c_steel = (110, 128, 145)
    c_very_dark = (30, 33, 38)
    c_eye = (140, 160, 180)
    c_nose = (22, 22, 26)

    def p(x, y):
        return (cx + int(x * s), cy + int(y * s))

    # Ears
    draw.polygon([p(-38, -48), p(-52, -28), p(-28, -30)], fill=c_very_dark)
    draw.polygon([p(38, -48), p(52, -28), p(28, -30)], fill=c_very_dark)

    # Cranium
    draw.polygon([p(-28, -42), p(0, -46), p(-16, -28)], fill=c_med)
    draw.polygon([p(28, -42), p(0, -46), p(16, -28)], fill=c_med)
    draw.polygon([p(-28, -42), p(-28, -28), p(-16, -28)], fill=c_dark)
    draw.polygon([p(28, -42), p(28, -28), p(16, -28)], fill=c_dark)

    # Brows (signature)
    draw.polygon([p(-32, -25), p(-5, -22), p(-18, -14)], fill=c_light)
    draw.polygon([p(32, -25), p(5, -22), p(18, -14)], fill=c_light)
    draw.polygon([p(-32, -25), p(-28, -28), p(-18, -14)], fill=c_med_light)
    draw.polygon([p(32, -25), p(28, -28), p(18, -14)], fill=c_med_light)

    # Eyes
    draw.ellipse([p(-22, -18), p(-14, -12)], fill=c_eye)
    draw.ellipse([p(14, -18), p(22, -12)], fill=c_eye)

    # Cheeks
    draw.polygon([p(-32, -25), p(-36, -8), p(-18, -14)], fill=c_dark)
    draw.polygon([p(32, -25), p(36, -8), p(18, -14)], fill=c_dark)

    # Nose bridge
    draw.polygon([p(-5, -22), p(5, -22), p(0, -8)], fill=c_med)
    draw.polygon([p(-5, -22), p(-12, -10), p(0, -8)], fill=c_med_light)
    draw.polygon([p(5, -22), p(12, -10), p(0, -8)], fill=c_med_light)

    # Nose
    draw.polygon([p(-6, -2), p(6, -2), p(0, 4)], fill=c_nose)

    # Mustache (wide)
    draw.polygon([p(-36, -8), p(-12, -10), p(-22, 8)], fill=c_med_light)
    draw.polygon([p(36, -8), p(12, -10), p(22, 8)], fill=c_med_light)
    draw.polygon([p(-12, -10), p(0, -2), p(-10, 8)], fill=c_light)
    draw.polygon([p(12, -10), p(0, -2), p(10, 8)], fill=c_light)

    # Beard
    draw.polygon([p(-14, 8), p(14, 8), p(0, 10)], fill=c_med)
    draw.polygon([p(-14, 8), p(14, 8), p(-10, 28)], fill=c_med)
    draw.polygon([p(14, 8), p(-10, 28), p(10, 28)], fill=c_dark)
    draw.polygon([p(-10, 28), p(10, 28), p(0, 42)], fill=c_very_dark)


def generate_icon():
    """128x128 theme icon for Chrome Web Store."""
    print("Generating 128x128 icon...")
    size = 128
    img = Image.new("RGB", (size, size), CHARCOAL)
    draw = ImageDraw.Draw(img)

    # Rounded rectangle background
    draw.rounded_rectangle([4, 4, 124, 124], radius=24, fill=DARK)

    # Draw schnauzer centered
    draw_mini_schnauzer(draw, 64, 68, scale=1.1)

    img.save("images/icon_128.png", "PNG")
    print("  -> images/icon_128.png")


def generate_screenshot():
    """1280x800 screenshot showing theme in action."""
    print("Generating 1280x800 screenshot...")
    img = Image.new("RGB", (1280, 800), CHARCOAL)
    draw = ImageDraw.Draw(img)

    # Title bar (frame)
    draw.rectangle([0, 0, 1280, 38], fill=(26, 26, 26))

    # Tabs
    draw.rounded_rectangle([80, 6, 210, 38], radius=8, fill=(37, 37, 37))
    # Active tab text
    try:
        font = ImageFont.truetype("/System/Library/Fonts/SFNSText.ttf", 12)
    except (OSError, IOError):
        try:
            font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 12)
        except (OSError, IOError):
            font = ImageFont.load_default()

    draw.text((110, 14), "New Tab", fill=LIGHT, font=font, anchor="mm")

    # Inactive tab
    draw.text((260, 14), "GitHub", fill=(120, 120, 120), font=font, anchor="mm")

    # Traffic lights
    draw.ellipse([16, 12, 28, 24], fill=(255, 95, 87))
    draw.ellipse([34, 12, 46, 24], fill=(254, 188, 46))
    draw.ellipse([52, 12, 64, 24], fill=(40, 200, 64))

    # Toolbar
    draw.rectangle([0, 38, 1280, 78], fill=(37, 37, 37))

    # Omnibox
    draw.rounded_rectangle([120, 44, 1000, 72], radius=16, fill=(42, 42, 42))
    draw.text((560, 58), "Search or enter URL", fill=(160, 160, 164), font=font, anchor="mm")

    # Nav buttons
    draw.text((30, 58), "←", fill=(170, 170, 178), font=font, anchor="mm")
    draw.text((60, 58), "→", fill=(170, 170, 178), font=font, anchor="mm")
    draw.text((90, 58), "↻", fill=(170, 170, 178), font=font, anchor="mm")

    # Bookmarks bar
    draw.rectangle([0, 78, 1280, 100], fill=(37, 37, 37))
    try:
        small_font = ImageFont.truetype("/System/Library/Fonts/SFNSText.ttf", 11)
    except (OSError, IOError):
        try:
            small_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 11)
        except (OSError, IOError):
            small_font = ImageFont.load_default()
    bookmarks = ["☆ Bookmarks", "GitHub", "Stack Overflow", "Docs"]
    x_pos = 20
    for bm in bookmarks:
        draw.text((x_pos, 89), bm, fill=STEEL_BLUE, font=small_font, anchor="lm")
        x_pos += 120

    # NTP area — paste the geometric background
    ntp_bg = Image.open("images/ntp_geometric.png")
    ntp_bg = ntp_bg.resize((1280, 700), Image.LANCZOS)
    img.paste(ntp_bg, (0, 100))

    # Search bar on NTP
    draw.rounded_rectangle([340, 340, 940, 380], radius=22, fill=(42, 42, 42, 200), outline=(60, 60, 60))
    draw.text((640, 360), "Search Google or type a URL", fill=(160, 160, 164), font=font, anchor="mm")

    # Shortcut circles
    shortcut_labels = ["Gmail", "YouTube", "GitHub", "Reddit", "Maps", "Drive"]
    start_x = 340
    for i, label in enumerate(shortcut_labels):
        sx = start_x + i * 110
        draw.ellipse([sx, 420, sx + 56, 476], fill=(42, 42, 42), outline=(55, 55, 55))
        draw.text((sx + 28, 490), label, fill=(140, 140, 144), font=small_font, anchor="mm")

    img.save("images/screenshot_1280x800.png", "PNG")
    print("  -> images/screenshot_1280x800.png")


def generate_promo_small():
    """440x280 small promo tile."""
    print("Generating 440x280 promo tile...")
    img = Image.new("RGB", (440, 280), CHARCOAL)
    draw = ImageDraw.Draw(img)

    # Gradient background
    for y in range(280):
        ratio = y / 280
        r = int(26 + (37 - 26) * ratio)
        g = int(26 + (37 - 26) * ratio)
        b = int(26 + (37 - 26) * ratio)
        draw.line([(0, y), (440, y)], fill=(r, g, b))

    # Draw schnauzer
    draw_mini_schnauzer(draw, 220, 120, scale=2.0)

    # Title
    try:
        title_font = ImageFont.truetype("/System/Library/Fonts/SFNSText.ttf", 22)
        sub_font = ImageFont.truetype("/System/Library/Fonts/SFNSText.ttf", 12)
    except (OSError, IOError):
        try:
            title_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 22)
            sub_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 12)
        except (OSError, IOError):
            title_font = ImageFont.load_default()
            sub_font = ImageFont.load_default()

    draw.text((220, 225), "Midnight Schnauzer", fill=LIGHT, font=title_font, anchor="mm")
    draw.text((220, 252), "A dark theme for schnauzer lovers", fill=STEEL_BLUE, font=sub_font, anchor="mm")

    img.save("images/promo_440x280.png", "PNG")
    print("  -> images/promo_440x280.png")


def generate_promo_marquee():
    """1400x560 marquee promo tile."""
    print("Generating 1400x560 marquee tile...")
    img = Image.new("RGB", (1400, 560), CHARCOAL)
    draw = ImageDraw.Draw(img)

    # Gradient background
    for y in range(560):
        ratio = y / 560
        r = int(22 + (35 - 22) * ratio)
        g = int(22 + (35 - 22) * ratio)
        b = int(24 + (38 - 24) * ratio)
        draw.line([(0, y), (1400, y)], fill=(r, g, b))

    # Draw schnauzer on the left
    draw_mini_schnauzer(draw, 350, 280, scale=4.0)

    # Title on the right
    try:
        title_font = ImageFont.truetype("/System/Library/Fonts/SFNSText.ttf", 48)
        sub_font = ImageFont.truetype("/System/Library/Fonts/SFNSText.ttf", 20)
    except (OSError, IOError):
        try:
            title_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 48)
            sub_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 20)
        except (OSError, IOError):
            title_font = ImageFont.load_default()
            sub_font = ImageFont.load_default()

    draw.text((900, 240), "Midnight", fill=LIGHT, font=title_font, anchor="mm")
    draw.text((900, 300), "Schnauzer", fill=LIGHT, font=title_font, anchor="mm")
    draw.text((900, 350), "Sleek dark theme  •  Easy on the eyes  •  Any lighting", fill=STEEL_BLUE, font=sub_font, anchor="mm")

    img.save("images/promo_1400x560.png", "PNG")
    print("  -> images/promo_1400x560.png")


if __name__ == "__main__":
    os.makedirs("images", exist_ok=True)
    generate_icon()
    generate_screenshot()
    generate_promo_small()
    generate_promo_marquee()
    print("\nAll store assets generated!")
