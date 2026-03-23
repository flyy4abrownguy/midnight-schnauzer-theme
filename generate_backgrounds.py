"""Generate two schnauzer-themed NTP backgrounds for the Midnight Schnauzer Chrome theme.

Schnauzer anatomy reference:
- Rectangular/boxy head (wider than tall from front view)
- Prominent bushy eyebrows overhanging the eyes
- V-shaped folded ears sitting high on head, flopping forward
- Square blocky muzzle
- Wide bushy mustache/whiskers extending past cheeks
- Long rectangular beard hanging straight down from chin
- Dark nose centered on muzzle
- Overall silhouette is very distinctive: boxy + hairy
"""

from PIL import Image, ImageDraw, ImageFilter
import math

WIDTH, HEIGHT = 1920, 1080

# Color palette
CHARCOAL = (26, 26, 26)
DARK = (37, 37, 37)
MID_GRAY = (51, 51, 51)
STEEL_BLUE = (122, 139, 154)
STEEL_BLUE_DIM = (80, 95, 108)
LIGHT = (232, 232, 236)


def radial_gradient(w, h, center_color, edge_color, cx=0.5, cy=0.45):
    """Create a radial gradient background."""
    img = Image.new("RGB", (w, h))
    pixels = img.load()
    max_dist = math.sqrt((w * cx) ** 2 + (h * cy) ** 2) * 1.2
    for y in range(h):
        for x in range(w):
            dist = math.sqrt((x - w * cx) ** 2 + (y - h * cy) ** 2)
            ratio = min(dist / max_dist, 1.0)
            ratio = ratio ** 0.8
            r = int(center_color[0] + (edge_color[0] - center_color[0]) * ratio)
            g = int(center_color[1] + (edge_color[1] - center_color[1]) * ratio)
            b = int(center_color[2] + (edge_color[2] - center_color[2]) * ratio)
            pixels[x, y] = (r, g, b)
    return img


def draw_schnauzer_silhouette(draw, cx, cy, scale=1.0, color=(51, 51, 51)):
    """Draw a recognizable schnauzer head silhouette.

    Anatomy-first approach:
    - Start with the boxy cranium
    - Add V-shaped folded ears
    - Add prominent rectangular eyebrow ridges
    - Add square muzzle with mustache flaring out
    - Add long rectangular beard
    """
    s = scale

    # ---- CRANIUM (boxy rectangle, slightly rounded) ----
    cranium_w = int(130 * s)
    cranium_top = cy - int(160 * s)
    cranium_bot = cy - int(20 * s)
    draw.rounded_rectangle(
        [cx - cranium_w, cranium_top, cx + cranium_w, cranium_bot],
        radius=int(30 * s),
        fill=color,
    )

    # ---- EARS (V-shaped, folded forward, sitting on top corners of head) ----
    # Left ear - triangular flap folding forward
    ear_w = int(55 * s)
    ear_h = int(90 * s)
    ear_top = cranium_top - int(30 * s)  # slightly above cranium

    # Left ear
    left_ear_cx = cx - cranium_w + int(25 * s)
    draw.polygon([
        (left_ear_cx - ear_w, ear_top),           # outer top
        (left_ear_cx - ear_w + int(10*s), cranium_top + int(40*s)),  # outer bottom fold
        (left_ear_cx + int(15*s), cranium_top + int(15*s)),          # inner bottom
        (left_ear_cx + int(5*s), ear_top - int(5*s)),                # inner top
    ], fill=color)

    # Right ear (mirrored)
    right_ear_cx = cx + cranium_w - int(25 * s)
    draw.polygon([
        (right_ear_cx + ear_w, ear_top),
        (right_ear_cx + ear_w - int(10*s), cranium_top + int(40*s)),
        (right_ear_cx - int(15*s), cranium_top + int(15*s)),
        (right_ear_cx - int(5*s), ear_top - int(5*s)),
    ], fill=color)

    # ---- EYEBROWS (thick, bushy, overhanging — key schnauzer feature) ----
    brow_y = cy - int(80 * s)
    brow_thickness = int(32 * s)
    brow_width = int(75 * s)
    brow_gap = int(20 * s)

    # Left eyebrow - angled slightly outward, bushy
    draw.rounded_rectangle(
        [cx - cranium_w - int(10*s), brow_y - brow_thickness,
         cx - brow_gap, brow_y + int(8*s)],
        radius=int(12 * s),
        fill=color,
    )
    # Right eyebrow
    draw.rounded_rectangle(
        [cx + brow_gap, brow_y - brow_thickness,
         cx + cranium_w + int(10*s), brow_y + int(8*s)],
        radius=int(12 * s),
        fill=color,
    )

    # ---- MUZZLE (square, blocky) ----
    muzzle_w = int(70 * s)
    muzzle_top = cy - int(30 * s)
    muzzle_bot = cy + int(30 * s)
    draw.rounded_rectangle(
        [cx - muzzle_w, muzzle_top, cx + muzzle_w, muzzle_bot],
        radius=int(15 * s),
        fill=color,
    )

    # ---- MUSTACHE / WHISKERS (wide, bushy, extending past cheeks) ----
    # This is the wide bushy whisker area — wider than the cranium
    mustache_w = int(160 * s)
    mustache_top = cy - int(10 * s)
    mustache_bot = cy + int(50 * s)
    draw.rounded_rectangle(
        [cx - mustache_w, mustache_top, cx + mustache_w, mustache_bot],
        radius=int(20 * s),
        fill=color,
    )

    # Whisker tufts on sides (slightly lighter or same color, extending out)
    for side in [-1, 1]:
        tuft_cx = cx + side * int(145 * s)
        draw.ellipse(
            [tuft_cx - int(30*s), mustache_top + int(5*s),
             tuft_cx + int(30*s), mustache_bot - int(5*s)],
            fill=color,
        )

    # ---- NOSE (prominent, centered on muzzle) ----
    nose_y = cy + int(5 * s)
    nose_w = int(22 * s)
    nose_h = int(16 * s)
    darker = tuple(max(0, c - 12) for c in color)
    draw.rounded_rectangle(
        [cx - nose_w, nose_y - nose_h, cx + nose_w, nose_y + nose_h],
        radius=int(8 * s),
        fill=darker,
    )

    # ---- BEARD (long, rectangular, hanging straight down — key feature) ----
    beard_top = cy + int(40 * s)
    beard_bot = cy + int(200 * s)
    beard_w = int(65 * s)
    draw.rounded_rectangle(
        [cx - beard_w, beard_top, cx + beard_w, beard_bot],
        radius=int(25 * s),
        fill=color,
    )
    # Beard narrows slightly at bottom
    beard_narrow_top = cy + int(140 * s)
    beard_narrow_w = int(50 * s)
    draw.rounded_rectangle(
        [cx - beard_narrow_w, beard_narrow_top, cx + beard_narrow_w, beard_bot + int(20*s)],
        radius=int(20 * s),
        fill=color,
    )


def generate_silhouette():
    """Option 1: Subtle schnauzer silhouette on dark gradient."""
    print("Generating silhouette background...")
    img = radial_gradient(WIDTH, HEIGHT, DARK, CHARCOAL)
    draw = ImageDraw.Draw(img)

    # Draw schnauzer silhouette, centered, subtle
    silhouette_color = (42, 42, 46)  # just barely visible
    draw_schnauzer_silhouette(draw, WIDTH // 2, HEIGHT // 2 - 30, scale=1.5, color=silhouette_color)

    # Soft blur for subtlety
    img = img.filter(ImageFilter.GaussianBlur(radius=4))

    img.save("images/ntp_silhouette.png", "PNG")
    print("  -> images/ntp_silhouette.png")
    return img


def generate_geometric():
    """Option 2: Low-poly geometric schnauzer using triangular facets.

    Build the schnauzer face from defined vertices, then fill triangles
    with varying shades to create the faceted look.
    """
    print("Generating geometric background...")
    img = radial_gradient(WIDTH, HEIGHT, (30, 32, 35), (18, 18, 20))
    draw = ImageDraw.Draw(img)

    cx, cy = WIDTH // 2, HEIGHT // 2 - 30
    s = 1.6

    # Color palette for facets — higher contrast for visibility
    c_dark = (40, 44, 50)
    c_med_dark = (55, 62, 70)
    c_med = (70, 78, 88)
    c_med_light = (85, 95, 108)
    c_light = (100, 112, 126)
    c_steel = (110, 128, 145)
    c_steel_bright = (130, 148, 165)
    c_very_dark = (30, 33, 38)
    c_highlight = (120, 138, 155)
    c_nose = (22, 22, 26)
    c_eye = (140, 160, 180)

    def p(x, y):
        return (cx + int(x * s), cy + int(y * s))

    # ============ VERTICES (anatomy-based) ============
    # Define key points of schnauzer face

    # Cranium outline
    head_tl = p(-110, -145)   # top-left cranium
    head_tr = p(110, -145)    # top-right cranium
    head_ml = p(-120, -80)    # mid-left cranium
    head_mr = p(120, -80)     # mid-right
    forehead_c = p(0, -140)   # top center
    forehead_l = p(-60, -135) # upper left
    forehead_r = p(60, -135)  # upper right

    # Ears (V-shaped folded)
    ear_l_top = p(-145, -170)
    ear_l_outer = p(-165, -110)
    ear_l_inner = p(-105, -120)

    ear_r_top = p(145, -170)
    ear_r_outer = p(165, -110)
    ear_r_inner = p(105, -120)

    # Brow ridge
    brow_l_outer = p(-125, -75)
    brow_l_inner = p(-20, -70)
    brow_l_peak = p(-75, -95)
    brow_r_outer = p(125, -75)
    brow_r_inner = p(20, -70)
    brow_r_peak = p(75, -95)

    # Eyes (small points under brows)
    eye_l = p(-70, -60)
    eye_r = p(70, -60)

    # Cheeks
    cheek_l = p(-120, -30)
    cheek_r = p(120, -30)

    # Muzzle / nose bridge
    muzzle_tl = p(-45, -40)
    muzzle_tr = p(45, -40)
    nose_top = p(0, -25)
    nose_l = p(-20, 5)
    nose_r = p(20, 5)
    nose_bot = p(0, 12)

    # Mustache (wide, bushy)
    must_l_outer = p(-140, 10)
    must_l_mid = p(-100, 25)
    must_r_outer = p(140, 10)
    must_r_mid = p(100, 25)
    must_l_inner = p(-50, 20)
    must_r_inner = p(50, 20)
    must_center = p(0, 30)

    # Beard (long rectangular)
    beard_tl = p(-55, 35)
    beard_tr = p(55, 35)
    beard_ml = p(-50, 90)
    beard_mr = p(50, 90)
    beard_bl = p(-40, 140)
    beard_br = p(40, 140)
    beard_bot = p(0, 160)

    # ============ TRIANGLES ============

    # --- LEFT EAR ---
    draw.polygon([ear_l_top, ear_l_outer, ear_l_inner], fill=c_very_dark)
    draw.polygon([ear_l_top, ear_l_inner, head_tl], fill=c_dark)
    draw.polygon([ear_l_outer, ear_l_inner, head_ml], fill=c_very_dark)

    # --- RIGHT EAR ---
    draw.polygon([ear_r_top, ear_r_outer, ear_r_inner], fill=c_very_dark)
    draw.polygon([ear_r_top, ear_r_inner, head_tr], fill=c_dark)
    draw.polygon([ear_r_outer, ear_r_inner, head_mr], fill=c_very_dark)

    # --- FOREHEAD ---
    draw.polygon([head_tl, forehead_c, forehead_l], fill=c_med_dark)
    draw.polygon([head_tr, forehead_c, forehead_r], fill=c_med)
    draw.polygon([head_tl, forehead_l, head_ml], fill=c_dark)
    draw.polygon([head_tr, forehead_r, head_mr], fill=c_dark)
    draw.polygon([forehead_l, forehead_c, brow_l_inner], fill=c_med)
    draw.polygon([forehead_r, forehead_c, brow_r_inner], fill=c_med_dark)
    draw.polygon([forehead_l, head_ml, brow_l_peak], fill=c_med_dark)
    draw.polygon([forehead_r, head_mr, brow_r_peak], fill=c_med_dark)
    draw.polygon([forehead_l, brow_l_peak, brow_l_inner], fill=c_med)
    draw.polygon([forehead_r, brow_r_peak, brow_r_inner], fill=c_med)

    # --- EYEBROWS (signature feature - lighter to stand out) ---
    draw.polygon([brow_l_peak, brow_l_outer, eye_l], fill=c_light)
    draw.polygon([brow_l_peak, brow_l_inner, eye_l], fill=c_steel)
    draw.polygon([head_ml, brow_l_outer, brow_l_peak], fill=c_med_light)

    draw.polygon([brow_r_peak, brow_r_outer, eye_r], fill=c_light)
    draw.polygon([brow_r_peak, brow_r_inner, eye_r], fill=c_steel)
    draw.polygon([head_mr, brow_r_outer, brow_r_peak], fill=c_med_light)

    # --- EYES (small bright triangles) ---
    eye_l_bot = p(-70, -48)
    eye_r_bot = p(70, -48)
    draw.polygon([eye_l, p(-80, -55), eye_l_bot], fill=c_eye)
    draw.polygon([eye_l, p(-60, -55), eye_l_bot], fill=c_eye)
    draw.polygon([eye_r, p(80, -55), eye_r_bot], fill=c_eye)
    draw.polygon([eye_r, p(60, -55), eye_r_bot], fill=c_eye)

    # --- CHEEKS (sides of face below brows) ---
    draw.polygon([brow_l_outer, head_ml, cheek_l], fill=c_dark)
    draw.polygon([brow_l_outer, cheek_l, eye_l], fill=c_med_dark)
    draw.polygon([brow_r_outer, head_mr, cheek_r], fill=c_dark)
    draw.polygon([brow_r_outer, cheek_r, eye_r], fill=c_med_dark)

    # --- NOSE BRIDGE / MUZZLE ---
    draw.polygon([brow_l_inner, brow_r_inner, nose_top], fill=c_med)
    draw.polygon([brow_l_inner, eye_l, muzzle_tl], fill=c_med_dark)
    draw.polygon([brow_r_inner, eye_r, muzzle_tr], fill=c_med_dark)
    draw.polygon([brow_l_inner, muzzle_tl, nose_top], fill=c_med_light)
    draw.polygon([brow_r_inner, muzzle_tr, nose_top], fill=c_med_light)
    draw.polygon([muzzle_tl, nose_top, nose_l], fill=c_med)
    draw.polygon([muzzle_tr, nose_top, nose_r], fill=c_med)

    # --- NOSE (dark, prominent) ---
    draw.polygon([nose_l, nose_top, nose_r], fill=c_nose)
    draw.polygon([nose_l, nose_r, nose_bot], fill=c_nose)

    # --- MUSTACHE (wide bushy whiskers - signature feature) ---
    # Left whiskers
    draw.polygon([cheek_l, muzzle_tl, must_l_outer], fill=c_med_dark)
    draw.polygon([muzzle_tl, must_l_outer, must_l_mid], fill=c_med_light)
    draw.polygon([muzzle_tl, must_l_mid, must_l_inner], fill=c_light)
    draw.polygon([muzzle_tl, nose_l, must_l_inner], fill=c_med)
    draw.polygon([must_l_outer, must_l_mid, p(-130, 35)], fill=c_med_dark)

    # Right whiskers
    draw.polygon([cheek_r, muzzle_tr, must_r_outer], fill=c_med_dark)
    draw.polygon([muzzle_tr, must_r_outer, must_r_mid], fill=c_med_light)
    draw.polygon([muzzle_tr, must_r_mid, must_r_inner], fill=c_light)
    draw.polygon([muzzle_tr, nose_r, must_r_inner], fill=c_med)
    draw.polygon([must_r_outer, must_r_mid, p(130, 35)], fill=c_med_dark)

    # Center mustache under nose
    draw.polygon([nose_l, must_l_inner, must_center], fill=c_med_light)
    draw.polygon([nose_r, must_r_inner, must_center], fill=c_med_light)
    draw.polygon([nose_l, nose_bot, must_center], fill=c_med)
    draw.polygon([nose_r, nose_bot, must_center], fill=c_med)

    # --- BEARD (long, rectangular - signature feature) ---
    draw.polygon([must_l_inner, must_center, beard_tl], fill=c_med)
    draw.polygon([must_r_inner, must_center, beard_tr], fill=c_med)
    draw.polygon([must_center, beard_tl, beard_tr], fill=c_med_light)

    draw.polygon([beard_tl, beard_tr, beard_ml], fill=c_med_dark)
    draw.polygon([beard_tr, beard_ml, beard_mr], fill=c_med)

    draw.polygon([beard_ml, beard_mr, beard_bot], fill=c_dark)
    draw.polygon([beard_ml, beard_bl, beard_bot], fill=c_very_dark)
    draw.polygon([beard_mr, beard_br, beard_bot], fill=c_dark)

    # Whisker side connections to beard
    draw.polygon([must_l_mid, must_l_inner, beard_tl], fill=c_med_dark)
    draw.polygon([must_r_mid, must_r_inner, beard_tr], fill=c_med_dark)
    draw.polygon([must_l_mid, beard_tl, p(-130, 35)], fill=c_dark)
    draw.polygon([must_r_mid, beard_tr, p(130, 35)], fill=c_dark)

    img.save("images/ntp_geometric.png", "PNG")
    print("  -> images/ntp_geometric.png")
    return img


if __name__ == "__main__":
    generate_silhouette()
    generate_geometric()

    import shutil
    shutil.copy("images/ntp_geometric.png", "images/ntp_background.png")
    print("\nBoth backgrounds regenerated with proper schnauzer anatomy.")
