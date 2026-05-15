"""
Generate horse-trade-route-geo.png
Horse trade supply chain: Ormuz + Aden → Malabar ports → Vijayanagar interior
Sources: Barbosa, Nuniz, Nikitin (raw/articles/ folder)
"""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyArrowPatch
import matplotlib.patheffects as pe
import numpy as np

fig, ax = plt.subplots(figsize=(14, 10))
ax.set_facecolor("#d4e8f5")
fig.patch.set_facecolor("#f5f0e8")

# ── land polygon (rough Arabian Peninsula + Indian subcontinent) ──────────────
land_patches = [
    # Indian subcontinent (simplified)
    plt.Polygon([
        (60, 8), (68, 8), (72, 8), (77, 6), (80, 8), (80, 13), (80, 16),
        (80, 20), (77, 22), (73, 22), (72, 24), (70, 24), (68, 24),
        (67, 24), (66, 22), (63, 22), (61, 20), (60, 18), (60, 14), (60, 8)
    ], closed=True, facecolor="#e8dcc8", edgecolor="#b0a080", linewidth=0.8),
    # Arabian Peninsula (simplified)
    plt.Polygon([
        (32, 29), (37, 29), (43, 15), (50, 12), (57, 12), (60, 18),
        (58, 22), (55, 24), (50, 26), (45, 27), (40, 30), (37, 32),
        (35, 30), (32, 29)
    ], closed=True, facecolor="#e8dcc8", edgecolor="#b0a080", linewidth=0.8),
    # Persian / Arabian coast
    plt.Polygon([
        (56, 26), (58, 22), (60, 18), (60, 25), (57, 27), (56, 26)
    ], closed=True, facecolor="#e8dcc8", edgecolor="#b0a080", linewidth=0.8),
]
for p in land_patches:
    ax.add_patch(p)

# ── key locations ──────────────────────────────────────────────────────────────
# (lon, lat)
places = {
    # Supply ports
    "Ormuz":          (56.3, 27.0),
    "Aden":           (45.0, 12.8),
    # Malabar receiving ports
    "Calicut\n(Kozhikode)":  (75.8, 11.2),
    "Cannanore\n(Kannur)":   (75.4, 11.9),
    "Cochin\n(Kochi)":       (76.3, 9.9),
    "Quilon\n(Kollam)":      (76.6, 8.9),
    # Coromandel
    "Pulicat\n(Paleacate)":  (80.3, 13.4),
    # Interior destination
    "Vijayanagar\n(Hampi)":  (76.5, 15.3),
    # Portuguese
    "Goa (Port. 1510)":      (73.8, 15.5),
}

# ── sea routes (arrows) ───────────────────────────────────────────────────────
# Ormuz → Calicut, Ormuz → Cannanore
sea_routes = [
    # (start_key, end_key, label, offset_for_label)
    ("Ormuz",          "Calicut\n(Kozhikode)",  "Ormuz → Malabar\n(direct · horses)", (0, 1.2)),
    ("Aden",           "Calicut\n(Kozhikode)",  "Aden → Malabar\n(direct · horses)", (0, -1.0)),
    ("Ormuz",          "Cannanore\n(Kannur)",   "", None),
    ("Aden",           "Cannanore\n(Kannur)",   "", None),
]

def midpoint(a, b):
    return ((a[0]+b[0])/2, (a[1]+b[1])/2)

for (src, dst, label, lbl_off) in sea_routes:
    x0, y0 = places[src]
    x1, y1 = places[dst]
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0),
                arrowprops=dict(arrowstyle="-|>", color="#2166ac",
                                lw=1.6, connectionstyle="arc3,rad=-0.25"))
    if label:
        mx, my = midpoint((x0, y0), (x1, y1))
        mx += lbl_off[0]; my += lbl_off[1]
        ax.text(mx, my, label, fontsize=7, color="#1a4a80", ha="center",
                va="center", style="italic",
                path_effects=[pe.withStroke(linewidth=2, foreground="#d4e8f5")])

# Ormuz → Aden (return / alternative)
ax.annotate("", xy=(45.0, 12.8), xytext=(56.3, 27.0),
            arrowprops=dict(arrowstyle="-|>", color="#6baed6", lw=1.0,
                            linestyle="dashed", connectionstyle="arc3,rad=0.1"))

# ── land routes (horses inland) ───────────────────────────────────────────────
land_routes = [
    ("Calicut\n(Kozhikode)", "Vijayanagar\n(Hampi)"),
    ("Cannanore\n(Kannur)",  "Vijayanagar\n(Hampi)"),
    ("Goa (Port. 1510)",     "Vijayanagar\n(Hampi)"),
    ("Pulicat\n(Paleacate)", "Vijayanagar\n(Hampi)"),
]
for src, dst in land_routes:
    x0, y0 = places[src]
    x1, y1 = places[dst]
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0),
                arrowprops=dict(arrowstyle="-|>", color="#d6604d",
                                lw=1.4, connectionstyle="arc3,rad=0.1"))

# ── plot place markers ─────────────────────────────────────────────────────────
supply_ports  = {"Ormuz", "Aden"}
malabar_ports = {"Calicut\n(Kozhikode)", "Cannanore\n(Kannur)",
                 "Cochin\n(Kochi)", "Quilon\n(Kollam)", "Pulicat\n(Paleacate)"}
portuguese    = {"Goa (Port. 1510)"}
capital       = {"Vijayanagar\n(Hampi)"}

for name, (lon, lat) in places.items():
    if name in supply_ports:
        color, marker, ms = "#2166ac", "D", 9
    elif name in portuguese:
        color, marker, ms = "#e31a1c", "s", 9
    elif name in capital:
        color, marker, ms = "#8B6914", "*", 18
    else:
        color, marker, ms = "#4dac26", "o", 8

    ax.plot(lon, lat, marker=marker, color=color, markersize=ms,
            zorder=5, markeredgecolor="white", markeredgewidth=0.8)

    # label positioning nudge
    nudge = {
        "Ormuz": (1.2, 0.3),
        "Aden": (-0.8, -1.0),
        "Calicut\n(Kozhikode)": (-2.5, 0),
        "Cannanore\n(Kannur)": (-2.8, 0),
        "Cochin\n(Kochi)": (0.4, -0.7),
        "Quilon\n(Kollam)": (0.5, -0.7),
        "Pulicat\n(Paleacate)": (0.5, 0.3),
        "Vijayanagar\n(Hampi)": (0, 0.9),
        "Goa (Port. 1510)": (-3.0, 0.0),
    }.get(name, (0.3, 0.3))

    ax.text(lon + nudge[0], lat + nudge[1], name,
            fontsize=8.5 if name in capital else 7.5,
            fontweight="bold" if name in capital | supply_ports else "normal",
            color="#1a1a1a", ha="center", va="center",
            path_effects=[pe.withStroke(linewidth=2, foreground="white")])

# ── price annotation box ──────────────────────────────────────────────────────
price_text = (
    "HORSE PRICES (Nuniz, c.1535)\n"
    "─────────────────────────\n"
    "Ormuz rate: 3 horses / 1,000 pardaos\n"
    "Dead at sea: paid for tails as proof\n"
    "Raichur spoils (1520): 4,000 horses\n"
    "Annual drain: est. millions of pardaos"
)
ax.text(35.5, 8.5, price_text, fontsize=7, family="monospace",
        va="bottom", ha="left",
        bbox=dict(boxstyle="round,pad=0.5", facecolor="#fffde7",
                  edgecolor="#b8860b", alpha=0.92))

# ── Portuguese disruption note ─────────────────────────────────────────────────
ax.text(68.5, 20.5,
        "Portuguese arrive 1498\nGoa captured 1510\n→ Vijayanagar now buys\n   through Portuguese",
        fontsize=7, color="#c0392b", ha="center",
        bbox=dict(boxstyle="round,pad=0.4", facecolor="#fff5f5",
                  edgecolor="#e31a1c", alpha=0.88))

# ── legend ────────────────────────────────────────────────────────────────────
legend_handles = [
    mpatches.Patch(facecolor="#2166ac", label="Supply port (Ormuz / Aden)"),
    mpatches.Patch(facecolor="#4dac26", label="Malabar receiving port"),
    mpatches.Patch(facecolor="#e31a1c", label="Portuguese Goa (from 1510)"),
    mpatches.Patch(facecolor="#8B6914", label="Vijayanagar capital (Hampi)"),
    plt.Line2D([0], [0], color="#2166ac", lw=1.8, label="Sea route (horses)"),
    plt.Line2D([0], [0], color="#d6604d", lw=1.4, label="Overland route (horses inland)"),
]
ax.legend(handles=legend_handles, loc="lower right", fontsize=7.5,
          framealpha=0.9, edgecolor="#999")

# ── axis / title ──────────────────────────────────────────────────────────────
ax.set_xlim(32, 84)
ax.set_ylim(5, 32)
ax.set_xlabel("Longitude", fontsize=8, color="#555")
ax.set_ylabel("Latitude",  fontsize=8, color="#555")
ax.set_title(
    "The Vijayanagar Horse Trade · c. 1443–1565\n"
    "Ormuz & Aden → Malabar Ports → Hampi",
    fontsize=12, fontweight="bold", pad=10, color="#1a1a1a"
)
ax.tick_params(labelsize=7, color="#999")
for spine in ax.spines.values():
    spine.set_edgecolor("#aaa")

plt.tight_layout()
out = "horse-trade-route-geo.png"
plt.savefig(out, dpi=150, bbox_inches="tight")
print(f"Saved: {out}")
