# Zapisz ten kod jako np. app.py i uruchom komendą: streamlit run app.py
# Do działania wymagane jest zainstalowanie bibliotek: streamlit, matplotlib, numpy

import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

st.set_page_config(page_title="Święty Mikołaj w Streamlit", layout="centered")

st.title("Interaktywna Scena ze Świętym Mikołajem 🎅")
st.write("Dostosuj wygląd Mikołaja i liczbę prezentów za pomocą suwaków w panelu bocznym.")

# --- PANEL BOCZNY (INTERFEJS UŻYTKOWNIKA) ---
st.sidebar.header("Ustawienia sceny")

# Regulacja długości brody
beard_length = st.sidebar.slider("Długość brody", min_value=0.5, max_value=2.5, value=1.35, step=0.1)

# Regulacja liczby prezentów
num_presents = st.sidebar.slider("Liczba prezentów po każdej stronie", min_value=0, max_value=4, value=4, step=1)


def draw_present(ax, x, y, w, h, box_color, ribbon_color, bow=True):
    """Rysuje prezent z prostokąta, wstążki i opcjonalnej kokardy."""
    # Pudełko
    box = patches.FancyBboxPatch(
        (x, y),
        w,
        h,
        boxstyle="round,pad=0.0,rounding_size=0.05",
        facecolor=box_color,
        edgecolor="#1f2933",
        linewidth=1.5,
        zorder=4,
    )
    ax.add_patch(box)

    # Pokrywka
    lid_h = min(0.18 * h, 0.14)
    lid = patches.Rectangle(
        (x - 0.03, y + h - lid_h),
        w + 0.06,
        lid_h,
        facecolor=box_color,
        edgecolor="#1f2933",
        linewidth=1.5,
        zorder=5,
    )
    ax.add_patch(lid)

    # Wstążka pionowa i pozioma
    rw = min(0.16 * w, 0.12)
    v_ribbon = patches.Rectangle(
        (x + w / 2 - rw / 2, y),
        rw,
        h,
        facecolor=ribbon_color,
        edgecolor="#1f2933",
        linewidth=1.0,
        zorder=5,
    )
    h_ribbon = patches.Rectangle(
        (x, y + h * 0.45 - rw / 2),
        w,
        rw,
        facecolor=ribbon_color,
        edgecolor="#1f2933",
        linewidth=1.0,
        zorder=5,
    )
    ax.add_patch(v_ribbon)
    ax.add_patch(h_ribbon)

    # Kokarda z dwóch elips i środkowego koła
    if bow:
        cy = y + h + 0.03
        cx = x + w / 2
        left_loop = patches.Ellipse(
            (cx - 0.12, cy + 0.05),
            0.22, 
            0.12,
            angle=25,
            facecolor=ribbon_color,
            edgecolor="#1f2933",
            linewidth=1.2,
            zorder=6,
        )
        right_loop = patches.Ellipse(
            (cx + 0.12, cy + 0.05),
            0.22,
            0.12,
            angle=-25,
            facecolor=ribbon_color,
            edgecolor="#1f2933",
            linewidth=1.2,
            zorder=6,
        )
        knot = patches.Circle(
            (cx, cy + 0.03),
            0.055,
            facecolor=ribbon_color,
            edgecolor="#1f2933",
            linewidth=1.2,
            zorder=7,
        )
        ax.add_patch(left_loop)
        ax.add_patch(right_loop)
        ax.add_patch(knot)


def draw_santa_scene(beard_val, presents_count):
    fig, ax = plt.subplots(figsize=(9, 8))
    ax.set_xlim(-5, 5)
    ax.set_ylim(-4, 6)
    ax.set_aspect("equal")
    ax.axis("off")

    # Tło (zimowe niebo i śnieg na dole)
    sky = patches.Rectangle((-5, -4), 10, 10, facecolor="#162b49", zorder=0)
    snow_ground = patches.Ellipse(
        (0, -3.7), 12, 2.2, facecolor="#f0f7ff", edgecolor="none", zorder=1
    )
    ax.add_patch(sky)
    ax.add_patch(snow_ground)

    # Płatki śniegu
    rng = np.random.default_rng(42)
    snow_x = rng.uniform(-4.6, 4.6, 45)
    snow_y = rng.uniform(-2.3, 5.6, 45)
    snow_r = rng.uniform(0.03, 0.08, 45)
    for sx, sy, sr in zip(snow_x, snow_y, snow_r):
        ax.add_patch(
            patches.Circle((sx, sy), sr, facecolor="white", alpha=0.85, zorder=2)
        )

    # --- ŚWIĘTY MIKOŁAJ ---
    # Buty
    for side in (-1, 1):
        boot_leg = patches.Rectangle(
            (side * 0.85 - 0.35, -2.5),
            0.7,
            0.65,
            facecolor="#1e242b",
            edgecolor="#111",
            linewidth=1.5,
            zorder=3,
        )
        boot_foot = patches.Ellipse(
            (side * 0.95 + side * 0.12, -2.55),
            1.05,
            0.42,
            facecolor="#1e242b",
            edgecolor="#111",
            linewidth=1.5,
            zorder=3,
        )
        ax.add_patch(boot_leg)
        ax.add_patch(boot_foot)

    # Ręce
    left_arm = patches.Polygon(
        [(-1.35, 1.35), (-2.35, 0.35), (-1.95, -0.05), (-1.15, 0.85)],
        closed=True,
        facecolor="#d62828",
        edgecolor="#1f2933",
        linewidth=1.5,
        zorder=3,
    )
    right_arm = patches.Polygon(
        [(1.35, 1.35), (2.35, 0.45), (1.95, 0.05), (1.15, 0.85)],
        closed=True,
        facecolor="#d62828",
        edgecolor="#1f2933",
        linewidth=1.5,
        zorder=3,
    )
    ax.add_patch(left_arm)
    ax.add_patch(right_arm)

    for gx, gy in [(-2.22, 0.12), (2.22, 0.22)]:
        glove = patches.Circle(
            (gx, gy), 0.36, facecolor="#1e242b", edgecolor="#111", linewidth=1.5, zorder=4
        )
        cuff = patches.Ellipse(
            (gx + (0.15 if gx < 0 else -0.15), gy + 0.22),
            0.62,
            0.26,
            angle=(-35 if gx < 0 else 35),
            facecolor="white",
            edgecolor="#1f2933",
            linewidth=1.2,
            zorder=5,
        )
        ax.add_patch(glove)
        ax.add_patch(cuff)

    # Brzuch / tułów
    belly = patches.Ellipse(
        (0, 0.05),
        3.5,
        3.9,
        facecolor="#d62828",
        edgecolor="#1f2933",
        linewidth=1.8,
        zorder=4,
    )
    ax.add_patch(belly)

    # Pas futra
    fur_stripe = patches.Rectangle(
        (-0.22, -1.8),
        0.44,
        3.55,
        facecolor="#f8fafc",
        edgecolor="#1f2933",
        linewidth=1.2,
        zorder=4,
    )
    ax.add_patch(fur_stripe)

    # Pas i klamra
    belt = patches.Rectangle(
        (-1.72, -0.35),
        3.44,
        0.42,
        facecolor="#1e242b",
        edgecolor="#111",
        linewidth=1.5,
        zorder=5,
    )
    buckle_outer = patches.FancyBboxPatch(
        (-0.34, -0.42),
        0.68,
        0.56,
        boxstyle="round,pad=0.0,rounding_size=0.06",
        facecolor="#f4b41a",
        edgecolor="#1f2933",
        linewidth=1.5,
        zorder=6,
    )
    buckle_inner = patches.Rectangle(
        (-0.16, -0.26),
        0.32,
        0.24,
        facecolor="#1e242b",
        edgecolor="#1f2933",
        linewidth=1.2,
        zorder=7,
    )
    ax.add_patch(belt)
    ax.add_patch(buckle_outer)
    ax.add_patch(buckle_inner)

    # Guziki
    for gy in (-0.95, 0.55, 1.05):
        ax.add_patch(
            patches.Circle(
                (0, gy), 0.11, facecolor="#1e242b", edgecolor="#111", linewidth=1.0, zorder=6
            )
        )

    # Głowa
    head = patches.Circle(
        (0, 2.35), 0.92, facecolor="#fbd3b4", edgecolor="#1f2933", linewidth=1.5, zorder=5
    )
    ax.add_patch(head)

    for cx in (-0.48, 0.48):
        ax.add_patch(
            patches.Ellipse(
                (cx, 2.22), 0.28, 0.16, facecolor="#f48c7f", alpha=0.65, zorder=6
            )
        )

    nose = patches.Ellipse(
        (0, 2.32), 0.34, 0.24, facecolor="#e59879", edgecolor="#1f2933", linewidth=1.2, zorder=7
    )
    ax.add_patch(nose)

    for ex in (-0.32, 0.32):
        ax.add_patch(patches.Circle((ex, 2.52), 0.09, facecolor="#111", zorder=7))
        ax.add_patch(patches.Circle((ex - 0.03, 2.55), 0.03, facecolor="white", zorder=8))
        brow = patches.Ellipse(
            (ex, 2.72), 0.34, 0.11, angle=(12 if ex < 0 else -12), facecolor="white", zorder=7
        )
        ax.add_patch(brow)

    # --- INTERAKTYWNA BRODA MIKOŁAJA ---
    # Używamy suwaka `beard_val` do ustalenia wysokości i zasięgu brody
    beard_main = patches.Ellipse(
        (0, 2.2 - (beard_val * 0.5)), 
        1.85, 
        beard_val, 
        facecolor="white", 
        edgecolor="#cbd5e1", 
        linewidth=1.3, 
        zorder=6
    )
    beard_bottom = patches.Ellipse(
        (0, 2.2 - (beard_val * 0.8)), 
        1.3, 
        beard_val * 0.65, 
        facecolor="white", 
        edgecolor="#cbd5e1", 
        linewidth=1.3, 
        zorder=6
    )
    
    mustache_l = patches.Ellipse(
        (-0.28, 2.08), 0.62, 0.24, angle=-12, facecolor="white", edgecolor="#cbd5e1", linewidth=1.1, zorder=7
    )
    mustache_r = patches.Ellipse(
        (0.28, 2.08), 0.62, 0.24, angle=12, facecolor="white", edgecolor="#cbd5e1", linewidth=1.1, zorder=7
    )
    ax.add_patch(beard_main)
    ax.add_patch(beard_bottom)
    ax.add_patch(mustache_l)
    ax.add_patch(mustache_r)

    # Czapka
    hat = patches.Polygon(
        [(-0.95, 2.95), (0.95, 2.95), (1.35, 4.55)],
        closed=True,
        facecolor="#d62828",
        edgecolor="#1f2933",
        linewidth=1.5,
        zorder=6,
    )
    hat_rim = patches.FancyBboxPatch(
        (-1.05, 2.82),
        2.1,
        0.32,
        boxstyle="round,pad=0.0,rounding_size=0.14",
        facecolor="white",
        edgecolor="#1f2933",
        linewidth=1.4,
        zorder=7,
    )
    pompom = patches.Circle(
        (1.42, 4.62), 0.26, facecolor="white", edgecolor="#1f2933", linewidth=1.4, zorder=7
    )
    ax.add_patch(hat)
    ax.add_patch(hat_rim)
    ax.add_patch(pompom)

    # --- WIELE PREZENTÓW (DYNAMICZNA ILOŚĆ) ---
    # Definicja listy wszystkich prezentów
    presents_left = [
        lambda: draw_present(ax, -4.3, -3.3, 1.25, 1.05, "#2a9d8f", "#f4b41a", bow=True),
        lambda: draw_present(ax, -3.1, -3.45, 0.95, 0.85, "#e76f51", "#fff3b0", bow=True),
        lambda: draw_present(ax, -4.0, -2.25, 0.95, 0.8, "#457b9d", "#ffb703", bow=True),
        lambda: draw_present(ax, -2.2, -3.55, 0.8, 0.7, "#9b5de5", "#fee440", bow=False)
    ]

    presents_right = [
        lambda: draw_present(ax, 2.1, -3.5, 1.15, 0.95, "#f77f00", "#003049", bow=True),
        lambda: draw_present(ax, 3.25, -3.35, 1.3, 1.15, "#3a86ff", "#ffbe0b", bow=True),
        lambda: draw_present(ax, 2.55, -2.55, 0.9, 0.78, "#06d6a0", "#ef476f", bow=True),
        lambda: draw_present(ax, 3.5, -2.2, 0.85, 0.72, "#ff006e", "#ffbe0b", bow=False)
    ]

    # Rysuj zdefiniowaną przez użytkownika liczbę prezentów
    for i in range(min(presents_count, len(presents_left))):
        presents_left[i]()
        
    for i in range(min(presents_count, len(presents_right))):
        presents_right[i]()

    # Mniejsze prezenty na pierwszym planie (zawsze widoczne)
    draw_present(ax, -1.35, -3.65, 0.72, 0.58, "#e63946", "#ffd166", bow=True)
    draw_present(ax, 1.25, -3.65, 0.75, 0.6, "#52b788", "#ffffff", bow=True)

    plt.tight_layout()
    return fig

# Generowanie i renderowanie wykresu w aplikacji Streamlit
fig_to_show = draw_santa_scene(beard_length, num_presents)
st.pyplot(fig_to_show)
