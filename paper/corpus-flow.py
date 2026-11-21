#!/usr/bin/env python3
"""Draw the study-2 corpus-flow figure (PRISMA-style).

Counts verified 2026-11-17 against results/bundle_eligibility_review.csv,
corpus/SOURCES.lock.json, corpus/parse_exceptions.json, and
results/labels/reference_labels_author_validated_v2.csv.
Output: paper/corpus-flow.pdf (vector) and paper/corpus-flow.png.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrow, Rectangle

plt.rcParams["font.family"] = "DejaVu Sans"

W, H = 10.0, 13.4
fig, ax = plt.subplots(figsize=(7.4, 8.5), dpi=300)
ax.set_xlim(0, W)
ax.set_ylim(1.85, H)
ax.axis("off")


def box(x, y, w, h, lines, bold_first=True, fill="white", lw=1.1, fs=8.6):
    ax.add_patch(Rectangle((x, y), w, h, facecolor=fill, edgecolor="black", lw=lw))
    n = len(lines)
    for i, (txt, bold) in enumerate(lines):
        yy = y + h - (i + 0.85) * (h / (n + 0.35))
        ax.text(x + w / 2, yy, txt, ha="center", va="center",
                fontsize=fs, fontweight="bold" if (bold and (i == 0 or not bold_first)) or (bold and bold_first) else "normal")


def varrow(x, y0, y1):
    ax.add_patch(FancyArrow(x, y0, 0, y1 - y0, width=0.02, head_width=0.16,
                            head_length=0.16, length_includes_head=True,
                            facecolor="black", edgecolor="black"))


def elbow(x_from, y_from, x_to, y_to):
    """Vertical drop from a shared bus line into a box top."""
    ax.plot([x_from, x_to], [y_from, y_from], color="black", lw=1.0)
    varrow(x_to, y_from, y_to)


MAIN_X, MAIN_W = 0.7, 5.9
CX = MAIN_X + MAIN_W / 2

# --- Stage 1: collected -------------------------------------------------
box(MAIN_X, 11.75, MAIN_W, 1.45, [
    ("Inputs collected", True),
    ("202 configuration bundles from 27 pinned public sources", False),
    ("snapshot 28 Oct 2026 \u00b7 corpus/SOURCES.lock.json", False),
    ("154 manifests \u00b7 28 Helm values overlays \u00b7 20 Helm default renders", False),
], fs=8.4)

# --- Exclusion side box: parse exceptions -------------------------------
box(7.05, 10.05, 2.85, 1.15, [
    ("Excluded: 7", True),
    ("non-standalone or invalid YAML", False),
    ("corpus/parse_exceptions.json", False),
], fs=7.8)
ax.annotate("", xy=(7.05, 10.62), xytext=(6.62, 10.62),
            arrowprops=dict(arrowstyle="->", color="black", lw=1.0,
                            linestyle=(0, (4, 2))))

# --- Stage 2: parseable ---------------------------------------------------
varrow(CX, 11.75, 11.15)
box(MAIN_X, 9.95, MAIN_W, 1.2, [
    ("Parseable as standalone YAML", True),
    ("195 bundles", False),
], fs=8.6)

# --- Stage 3: eligibility review ------------------------------------------
varrow(CX, 9.95, 9.5)
box(MAIN_X, 8.05, MAIN_W, 1.45, [
    ("Eligibility review", True),
    ("all 202 inputs carry a reviewed final decision", False),
    ("AI-assisted screening, author-validated", False),
    ("results/bundle_eligibility_review.csv", False),
], fs=8.2)

# --- Stage 4: three outcome boxes ------------------------------------------
OW, OH, OY = 3.13, 1.95, 5.55
xs = [0.15, 3.44, 6.73]
bus_y = 7.78
ax.plot([MAIN_X + 0.4, 9.55], [8.15, 8.15], color="white", lw=0)  # no-op keep
for x in xs:
    elbow(x + OW / 2, bus_y, x + OW / 2, OY + OH)
ax.plot([xs[0] + OW / 2, xs[-1] + OW / 2], [bus_y, bus_y], color="black", lw=1.0)
varrow(CX, 8.05, bus_y)

box(xs[0], OY, OW, OH, [
    ("Primary analysis set: 105", True),
    ("in-scope LLM inference", False),
    ("configurations", False),
    ("61 manifests \u00b7 28 Helm values", False),
    ("overlays \u00b7 16 Helm default renders", False),
], fill="#f0f0f0", fs=8.0)
box(xs[1], OY, OW, OH, [
    ("Supporting: 71", True),
    ("operators, schedulers,", False),
    ("controllers, GPU-sharing", False),
    ("examples \u2014 platform context,", False),
    ("not in the primary set", False),
], fs=8.0)
box(xs[2], OY, OW, OH, [
    ("Excluded: 19", True),
    ("non-LLM after inspection", False),
    ("", False),
    ("(the 7 unparseable inputs were", False),
    ("already excluded above)", False),
], fs=8.0)

# --- Stage 5: analysis ------------------------------------------------------
varrow(xs[0] + OW / 2, OY, 4.95)
box(0.85, 3.35, 8.3, 1.6, [
    ("Primary analysis", True),
    ("105 bundles \u00d7 28 rules = 2,940 bundle\u2013rule units", False),
    ("frozen reference labels v2:  PRESENT 647 \u00b7 ABSENT 738 \u00b7 U 697 \u00b7 NA 858", False),
], fill="#f0f0f0", fs=8.8)

# --- Footnote ---------------------------------------------------------------
ax.text(0.15, 2.75,
        "Preliminary screening proposed 100 primary / 69 supporting / 26 non-LLM-or-unclear / 7 exclude-pending;\n"
        "author review moved 5 bundles into the primary set and 2 into supporting (final: 105 / 71 / 19 / 7).",
        ha="left", va="top", fontsize=7.6, style="italic")

fig.subplots_adjust(left=0.01, right=0.99, top=0.99, bottom=0.01)
import os
_out = os.path.dirname(os.path.abspath(__file__))
fig.savefig(os.path.join(_out, "corpus-flow.pdf"))
fig.savefig(os.path.join(_out, "corpus-flow.png"))
print("written corpus-flow.pdf and corpus-flow.png next to this script")
