"""
Generates all local illustration assets for RENEWAI.
Run once with: python scripts/generate_assets.py
Requires only Pillow + numpy (no internet access needed).
All output PNGs are written to assets/images/ and are already
included in this project, so re-running is optional.
"""
import math
import os
import random

from PIL import Image, ImageDraw, ImageFilter, ImageFont

random.seed(42)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "images")
os.makedirs(OUT, exist_ok=True)

# ---------------------------------------------------------------- palette
DEEP_VIOLET = (76, 29, 149)
ROYAL_VIOLET = (109, 40, 217)
ELECTRIC_VIOLET = (139, 92, 246)
BRIGHT_PURPLE = (168, 85, 247)
LAVENDER = (196, 181, 253)
BG_1 = (11, 7, 18)
BG_2 = (16, 10, 26)
BG_3 = (24, 16, 37)
WHITE = (248, 250, 252)
LIGHT_LAV = (221, 214, 254)


def vertical_gradient(w, h, top, bottom):
    img = Image.new("RGB", (w, h), top)
    px = img.load()
    for y in range(h):
        t = y / max(h - 1, 1)
        r = int(top[0] + (bottom[0] - top[0]) * t)
        g = int(top[1] + (bottom[1] - top[1]) * t)
        b = int(top[2] + (bottom[2] - top[2]) * t)
        for x in range(w):
            px[x, y] = (r, g, b)
    return img


def radial_glow(img, center, radius, color, intensity=140):
    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    cx, cy = center
    steps = 60
    for i in range(steps, 0, -1):
        r = radius * (i / steps)
        alpha = int(intensity * (1 - i / steps) ** 2)
        od.ellipse(
            [cx - r, cy - r, cx + r, cy + r],
            fill=(color[0], color[1], color[2], alpha),
        )
    overlay = overlay.filter(ImageFilter.GaussianBlur(20))
    img.paste(Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB"), (0, 0))
    return img


def add_particles(draw, w, h, n=90, color=LAVENDER):
    for _ in range(n):
        x, y = random.uniform(0, w), random.uniform(0, h)
        r = random.uniform(0.5, 2.2)
        a = random.randint(40, 160)
        draw.ellipse([x - r, y - r, x + r, y + r], fill=color + (a,))


def draw_solar_panel(draw, x, y, w, h, tilt_glow=True):
    # frame
    draw.rectangle([x, y, x + w, y + h], fill=(20, 14, 34), outline=ELECTRIC_VIOLET, width=2)
    cols, rows = 4, 3
    cw, ch = w / cols, h / rows
    for i in range(cols):
        for j in range(rows):
            cx0, cy0 = x + i * cw, y + j * ch
            cx1, cy1 = cx0 + cw - 3, cy0 + ch - 3
            shade = random.randint(0, 25)
            fill = (
                DEEP_VIOLET[0] + shade,
                DEEP_VIOLET[1] + shade,
                DEEP_VIOLET[2] + shade + 20,
            )
            draw.rectangle([cx0 + 1.5, cy0 + 1.5, cx1, cy1], fill=fill, outline=BRIGHT_PURPLE)


def draw_wind_turbine(base, x, y, height, blade_len, angle_offset=0):
    draw = ImageDraw.Draw(base, "RGBA")
    tower_w = height * 0.03
    top = (x, y - height)
    draw.line([x, y, x, y - height], fill=LAVENDER, width=max(2, int(tower_w)))
    draw.polygon(
        [(x - tower_w, y), (x + tower_w, y), (x + tower_w * 0.4, y - height), (x - tower_w * 0.4, y - height)],
        fill=(210, 200, 250),
    )
    hub = top
    for k in range(3):
        ang = math.radians(angle_offset + k * 120)
        bx = hub[0] + blade_len * math.sin(ang)
        by = hub[1] - blade_len * math.cos(ang)
        perp = math.radians(angle_offset + k * 120 + 90)
        w1 = (hub[0] + 5 * math.sin(perp), hub[1] - 5 * math.cos(perp))
        w2 = (hub[0] - 5 * math.sin(perp), hub[1] + 5 * math.cos(perp))
        draw.polygon([w1, w2, (bx, by)], fill=WHITE)
    draw.ellipse([hub[0] - 6, hub[1] - 6, hub[0] + 6, hub[1] + 6], fill=BRIGHT_PURPLE)


def draw_neural_net(draw, x, y, w, h, layers=(3, 5, 5, 4, 2), glow=True):
    xs = [x + w * i / (len(layers) - 1) for i in range(len(layers))]
    nodes = []
    for li, n in enumerate(layers):
        col = []
        for ni in range(n):
            ny = y + h * (ni + 1) / (n + 1)
            col.append((xs[li], ny))
        nodes.append(col)
    for li in range(len(nodes) - 1):
        for p1 in nodes[li]:
            for p2 in nodes[li + 1]:
                a = random.randint(25, 70)
                draw.line([p1, p2], fill=ELECTRIC_VIOLET + (a,), width=1)
    for col in nodes:
        for p in col:
            r = 5
            draw.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=BRIGHT_PURPLE + (255,))
            draw.ellipse([p[0] - r - 3, p[1] - r - 3, p[0] + r + 3, p[1] + r + 3], outline=LAVENDER + (120,))
    return nodes


def draw_energy_wave(draw, w, h, y_base, amplitude, color, alpha=90, phase=0):
    pts = []
    for px in range(0, w, 4):
        py = y_base + amplitude * math.sin((px / w) * 4 * math.pi + phase)
        pts.append((px, py))
    for i in range(len(pts) - 1):
        draw.line([pts[i], pts[i + 1]], fill=color + (alpha,), width=2)


def base_canvas(w, h):
    img = vertical_gradient(w, h, BG_1, BG_3).convert("RGBA")
    return img


def save(img, name):
    path = os.path.join(OUT, name)
    img.convert("RGB").save(path, "PNG", optimize=True)
    print("saved", path)


# ---------------------------------------------------------------- 1. hero / login art
def make_hero(name, w=900, h=1100):
    img = base_canvas(w, h)
    img = radial_glow(img, (w * 0.5, h * 0.25), 500, ELECTRIC_VIOLET, 120)
    img = radial_glow(img, (w * 0.2, h * 0.8), 400, ROYAL_VIOLET, 100)
    draw = ImageDraw.Draw(img, "RGBA")
    add_particles(draw, w, h, 140)
    for i in range(4):
        draw_energy_wave(draw, w, h, h * (0.55 + i * 0.03), 18 - i * 3, BRIGHT_PURPLE, 70, phase=i)
    # ground silhouette with solar panels
    draw.rectangle([0, h * 0.82, w, h], fill=(9, 6, 15))
    for i in range(3):
        draw_solar_panel(draw, w * 0.08 + i * w * 0.16, h * 0.72, w * 0.13, h * 0.09)
    # wind turbines on the horizon
    draw_wind_turbine(img, w * 0.72, h * 0.82, h * 0.30, w * 0.055, angle_offset=15)
    draw_wind_turbine(img, w * 0.85, h * 0.84, h * 0.22, w * 0.04, angle_offset=70)
    draw_wind_turbine(img, w * 0.60, h * 0.83, h * 0.18, w * 0.032, angle_offset=140)
    draw = ImageDraw.Draw(img, "RGBA")
    draw_neural_net(draw, w * 0.08, h * 0.04, w * 0.85, h * 0.35, layers=(3, 5, 6, 4, 2))
    img = img.filter(ImageFilter.GaussianBlur(0.3))
    save(img, name)


# ---------------------------------------------------------------- 2. solar illustration
def make_solar(name, w=800, h=600):
    img = base_canvas(w, h)
    img = radial_glow(img, (w * 0.5, h * 0.3), 350, BRIGHT_PURPLE, 110)
    draw = ImageDraw.Draw(img, "RGBA")
    # sun as glowing arcs
    draw.ellipse([w * 0.38, h * 0.08, w * 0.62, h * 0.32], outline=LAVENDER, width=3)
    for i in range(3):
        r = 0.14 + i * 0.03
        draw.ellipse(
            [w * 0.5 - w * r, h * 0.2 - h * r * 0.9, w * 0.5 + w * r, h * 0.2 + h * r * 0.9],
            outline=BRIGHT_PURPLE + (100 - i * 25,),
            width=2,
        )
    rows = 2
    cols = 3
    pw, ph = w * 0.24, h * 0.16
    for r in range(rows):
        for c in range(cols):
            draw_solar_panel(draw, w * 0.1 + c * (pw + 15), h * 0.5 + r * (ph + 15), pw, ph)
    add_particles(draw, w, h, 60)
    save(img, name)


# ---------------------------------------------------------------- 3. wind illustration
def make_wind(name, w=800, h=600):
    img = base_canvas(w, h)
    img = radial_glow(img, (w * 0.6, h * 0.3), 350, ELECTRIC_VIOLET, 110)
    draw_wind_turbine(img, w * 0.3, h * 0.85, h * 0.6, w * 0.09, angle_offset=10)
    draw_wind_turbine(img, w * 0.55, h * 0.88, h * 0.45, w * 0.07, angle_offset=95)
    draw_wind_turbine(img, w * 0.78, h * 0.9, h * 0.35, w * 0.05, angle_offset=200)
    draw = ImageDraw.Draw(img, "RGBA")
    for i in range(4):
        draw_energy_wave(draw, w, h, h * (0.2 + i * 0.05), 12, LAVENDER, 60, phase=i * 0.7)
    add_particles(draw, w, h, 70)
    save(img, name)


# ---------------------------------------------------------------- 4. smart grid
def make_grid(name, w=900, h=560):
    img = base_canvas(w, h)
    img = radial_glow(img, (w * 0.5, h * 0.5), 420, ROYAL_VIOLET, 100)
    draw = ImageDraw.Draw(img, "RGBA")
    nodes = []
    grid_c, grid_r = 6, 4
    for c in range(grid_c):
        for r in range(grid_r):
            jx = random.uniform(-15, 15)
            jy = random.uniform(-15, 15)
            x = w * (c + 0.5) / grid_c + jx
            y = h * (r + 0.5) / grid_r + jy
            nodes.append((x, y))
    for i, p1 in enumerate(nodes):
        for p2 in random.sample(nodes, 3):
            if p1 != p2 and math.dist(p1, p2) < w * 0.28:
                draw.line([p1, p2], fill=ELECTRIC_VIOLET + (90,), width=1)
    for p in nodes:
        r = random.uniform(3, 7)
        draw.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=BRIGHT_PURPLE + (230,))
        draw.ellipse([p[0] - r - 4, p[1] - r - 4, p[0] + r + 4, p[1] + r + 4], outline=LAVENDER + (100,))
    save(img, name)


# ---------------------------------------------------------------- 5. neural network / AI art
def make_neural(name, w=800, h=600):
    img = base_canvas(w, h)
    img = radial_glow(img, (w * 0.5, h * 0.5), 400, ELECTRIC_VIOLET, 130)
    draw = ImageDraw.Draw(img, "RGBA")
    draw_neural_net(draw, w * 0.08, h * 0.12, w * 0.85, h * 0.76, layers=(4, 6, 7, 6, 3))
    add_particles(draw, w, h, 50)
    save(img, name)


# ---------------------------------------------------------------- 6. transformer architecture
def make_transformer(name, w=800, h=900):
    img = base_canvas(w, h)
    img = radial_glow(img, (w * 0.5, h * 0.5), 450, ROYAL_VIOLET, 100)
    draw = ImageDraw.Draw(img, "RGBA")
    labels = [
        "Input Time Series",
        "Embedding",
        "Positional Encoding",
        "Multi-Head Attention",
        "Transformer Encoder",
        "PINN Physics Layer",
        "Prediction",
    ]
    n = len(labels)
    block_h = h * 0.09
    gap = (h - block_h * n) / (n + 1)
    y = gap
    try:
        font = ImageFont.truetype(
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 18
        )
    except Exception:
        font = ImageFont.load_default()
    for i, lab in enumerate(labels):
        bw = w * 0.7
        bx = (w - bw) / 2
        alpha_fill = 60 + i * 5
        draw.rounded_rectangle(
            [bx, y, bx + bw, y + block_h],
            radius=14,
            fill=(ELECTRIC_VIOLET[0], ELECTRIC_VIOLET[1], ELECTRIC_VIOLET[2], alpha_fill),
            outline=LAVENDER + (200,),
            width=2,
        )
        tw = draw.textlength(lab, font=font)
        draw.text((w / 2 - tw / 2, y + block_h / 2 - 10), lab, font=font, fill=WHITE + (255,))
        if i < n - 1:
            ax = w / 2
            ay0 = y + block_h
            ay1 = y + block_h + gap
            draw.line([(ax, ay0), (ax, ay1)], fill=BRIGHT_PURPLE + (200,), width=3)
            draw.polygon(
                [(ax - 6, ay1 - 10), (ax + 6, ay1 - 10), (ax, ay1)],
                fill=BRIGHT_PURPLE + (220,),
            )
        y += block_h + gap
    save(img, name)


# ---------------------------------------------------------------- 7. PINN / physics art
def make_pinn(name, w=800, h=600):
    img = base_canvas(w, h)
    img = radial_glow(img, (w * 0.3, h * 0.4), 350, BRIGHT_PURPLE, 110)
    img = radial_glow(img, (w * 0.75, h * 0.7), 300, ELECTRIC_VIOLET, 100)
    draw = ImageDraw.Draw(img, "RGBA")
    # sine-wave field lines representing physics + a small neural net overlay
    for i in range(8):
        draw_energy_wave(draw, w, h, h * (0.15 + i * 0.09), 20, LAVENDER, 55, phase=i * 0.5)
    draw_neural_net(draw, w * 0.55, h * 0.55, w * 0.38, h * 0.38, layers=(3, 4, 3))
    add_particles(draw, w, h, 60)
    save(img, name)


# ---------------------------------------------------------------- 8. dashboard hero (wide)
def make_dashboard_hero(name, w=1200, h=520):
    img = base_canvas(w, h)
    img = radial_glow(img, (w * 0.75, h * 0.5), 480, ELECTRIC_VIOLET, 120)
    img = radial_glow(img, (w * 0.15, h * 0.2), 300, ROYAL_VIOLET, 90)
    draw = ImageDraw.Draw(img, "RGBA")
    draw_solar_panel(draw, w * 0.62, h * 0.55, w * 0.14, h * 0.22)
    draw_wind_turbine(img, w * 0.85, h * 0.92, h * 0.7, w * 0.045, angle_offset=25)
    draw_wind_turbine(img, w * 0.95, h * 0.94, h * 0.5, w * 0.032, angle_offset=100)
    draw = ImageDraw.Draw(img, "RGBA")
    draw_neural_net(draw, w * 0.6, h * 0.05, w * 0.38, h * 0.45, layers=(3, 5, 5, 3))
    for i in range(3):
        draw_energy_wave(draw, w, h, h * (0.75 + i * 0.04), 10, LAVENDER, 60, phase=i)
    add_particles(draw, w, h, 90)
    save(img, name)


if __name__ == "__main__":
    make_hero("login_renewable.png")
    make_hero("registration_renewable.png", w=900, h=1100)
    make_dashboard_hero("dashboard_energy.png")
    make_dashboard_hero("renewable_hero.png")
    make_solar("solar_energy.png")
    make_wind("wind_energy.png")
    make_grid("smart_grid.png")
    make_neural("ai_neural_network.png")
    make_transformer("transformer.png")
    make_pinn("pinn_physics.png")
    print("All assets generated.")
