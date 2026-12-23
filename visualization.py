"""Matplotlib figures: circuits, histograms, comparison chart and protocol diagram."""

import matplotlib

matplotlib.use("Agg")  # draw off-screen; Streamlit displays the finished figure

import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch
from qiskit import QuantumCircuit

from .constants import MESSAGES

BACKGROUND = "#0d1530"
TEXT = "#e6edff"
MUTED = "#8fa0c8"
CYAN = "#22d3ee"
BLUE = "#3b82f6"
PURPLE = "#a855f7"
GRID = "#24305a"

CIRCUIT_STYLE = {
    "backgroundcolor": BACKGROUND,
    "textcolor": TEXT,
    "subtextcolor": TEXT,
    "linecolor": MUTED,
    "creglinecolor": MUTED,
    "gatetextcolor": "#061022",
    "gatefacecolor": CYAN,
    "barrierfacecolor": PURPLE,
    "displaycolor": {
        "h": [CYAN, "#061022"],
        "x": [PURPLE, "#ffffff"],
        "z": [BLUE, "#ffffff"],
        "id": ["#94a3b8", "#061022"],
        "cx": [BLUE, "#ffffff"],
        "measure": ["#e2e8f0", "#061022"],
    },
}


def circuit_figure(circuit: QuantumCircuit):
    """Qiskit's Matplotlib drawing in the dashboard's dark colours."""
    figure = circuit.draw(output="mpl", style=CIRCUIT_STYLE, fold=-1, scale=0.9)
    plt.close(figure)  # release pyplot's reference; the Figure stays usable
    return figure


def _style_axes(figure, axes) -> None:
    figure.patch.set_facecolor(BACKGROUND)
    axes.set_facecolor(BACKGROUND)
    axes.tick_params(colors=TEXT)
    for side in ("top", "right"):
        axes.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        axes.spines[side].set_color(GRID)
    axes.yaxis.grid(True, color=GRID, linewidth=0.8)
    axes.set_axisbelow(True)


def histogram_figure(counts: dict, message: str):
    """Measurement counts; the bar for Alice's message is highlighted."""
    figure, axes = plt.subplots(figsize=(7, 3.6))
    _style_axes(figure, axes)
    values = [counts[m] for m in MESSAGES]
    colors = [CYAN if m == message else PURPLE for m in MESSAGES]
    bars = axes.bar(MESSAGES, values, color=colors, width=0.6)
    axes.bar_label(bars, color=TEXT, padding=3)
    axes.set_ylim(0, max(values) * 1.18 or 1)
    axes.set_xlabel("Measured bits (c1 c0)", color=MUTED)
    axes.set_ylabel("Counts", color=MUTED)
    axes.set_title(f"Measurement results for message {message}", color=TEXT)
    figure.tight_layout()
    plt.close(figure)
    return figure


def comparison_figure(entangled: list, separable: list):
    """Fraction of shots recovering each message, with and without the Bell pair."""
    figure, axes = plt.subplots(figsize=(8, 3.8))
    _style_axes(figure, axes)
    positions = range(len(MESSAGES))
    for offset, results, color, label in (
        (-0.2, entangled, CYAN, "With Bell pair"),
        (0.2, separable, PURPLE, "Without entanglement"),
    ):
        bars = axes.bar([p + offset for p in positions],
                        [100 * r.success_frequency for r in results],
                        width=0.38, color=color, label=label)
        axes.bar_label(bars, fmt="%.0f%%", color=TEXT, padding=3)
    axes.set_xticks(list(positions), MESSAGES)
    axes.set_ylim(0, 135)
    axes.set_yticks(range(0, 101, 25))
    axes.set_xlabel("Message Alice sent", color=MUTED)
    axes.set_ylabel("Correctly recovered (%)", color=MUTED)
    axes.legend(facecolor=BACKGROUND, edgecolor=GRID, labelcolor=TEXT, ncols=2,
                loc="upper center")
    figure.tight_layout()
    plt.close(figure)
    return figure


def protocol_diagram():
    """Alice-to-Bob communication diagram."""
    figure, axes = plt.subplots(figsize=(10, 4.4))
    figure.patch.set_facecolor(BACKGROUND)
    axes.set_xlim(0, 10)
    axes.set_ylim(0, 4.4)
    axes.set_aspect("equal")
    axes.axis("off")

    def box(x, y, width, height, title, subtitle, color):
        axes.add_patch(FancyBboxPatch((x, y), width, height, boxstyle="round,pad=0.08",
                                      facecolor="#131d40", edgecolor=color, linewidth=2))
        axes.text(x + width / 2, y + height * 0.68, title, ha="center", va="center",
                  color=color, fontsize=13, fontweight="bold")
        axes.text(x + width / 2, y + height * 0.30, subtitle, ha="center", va="center",
                  color=TEXT, fontsize=9.5)

    def arrow(start, end, color, style="-"):
        axes.add_patch(FancyArrowPatch(start, end, arrowstyle="-|>", mutation_scale=18,
                                       color=color, linewidth=2, linestyle=style))

    box(0.2, 1.5, 2.4, 1.3, "ALICE", "Has 2 classical bits\nApplies I, X, Z or ZX", CYAN)
    box(7.4, 1.5, 2.4, 1.3, "BOB", "CNOT + H + measure\nRecovers 2 bits", PURPLE)
    box(3.8, 3.25, 2.4, 0.9, "Bell source", "(|00⟩ + |11⟩) / √2", BLUE)

    arrow((3.7, 3.6), (1.6, 2.95), BLUE, "--")
    arrow((6.3, 3.6), (8.4, 2.95), BLUE, "--")
    axes.text(2.2, 3.55, "qubit A", color=MUTED, ha="center", fontsize=9)
    axes.text(7.8, 3.55, "qubit B (shared in advance)", color=MUTED, ha="center", fontsize=9)

    arrow((2.75, 2.15), (7.25, 2.15), CYAN)
    axes.add_patch(Circle((5, 2.15), 0.2, facecolor=CYAN, edgecolor=TEXT))
    axes.text(5, 2.55, "Only ONE qubit is sent", color=TEXT, ha="center", fontsize=11)
    axes.text(1.4, 0.9, "Input: e.g. 10", color=CYAN, ha="center", fontsize=11)
    axes.text(8.6, 0.9, "Output: 10", color=PURPLE, ha="center", fontsize=11)
    axes.text(5, 0.35, "1 transmitted qubit + 1 pre-shared entangled qubit → 2 classical bits",
              color=MUTED, ha="center", fontsize=10)
    figure.tight_layout()
    plt.close(figure)
    return figure
