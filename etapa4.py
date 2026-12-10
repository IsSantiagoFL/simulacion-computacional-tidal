"""Calcula la sensibilidad del descenso de superficie en el punto de máxima potencia."""

import math
from pathlib import Path

from etapa3 import (
    BLUE,
    CHANNEL_AREA,
    DENSITY,
    DEPTH,
    GRAVITY,
    GRID,
    INK,
    REFERENCE_HEAD,
    REFERENCE_SPEED,
    TEAL,
    column,
    plt,
    write_csv,
)
from garrett_cummins import Channel, optimal_exit, optimal_inflow


GUIDES = (0.01, 0.05, 0.10)
OUTPUT = Path(__file__).resolve().parent / "resultados" / "etapa-4"


def drawdown_factor(relative_drawdown):
    """Recupera K tal que descenso/h = K U²/(gh) para el caso de referencia."""
    return relative_drawdown * GRAVITY * DEPTH / REFERENCE_SPEED**2


def sensitivity_rows():
    """Calcula los límites de cada guía para bloqueos entre 0,005 y 0,995."""
    rows = []
    for index in range(1, 200):
        blockage = index / 200
        channel = Channel(CHANNEL_AREA * blockage, CHANNEL_AREA, DEPTH, DENSITY, GRAVITY)
        inflow = optimal_inflow(channel, REFERENCE_SPEED)
        exit_flow = optimal_exit(channel, REFERENCE_HEAD)
        row = {"epsilon": blockage}
        for name, point in (("entrada", inflow), ("salida", exit_flow)):
            factor = drawdown_factor(point.relative_drawdown)
            row[f"K_{name}"] = factor
            for guide in GUIDES:
                suffix = f"{guide:.0%}".replace("%", "pct")
                froude = math.sqrt(guide / factor)
                row[f"Fr_ref_max_{name}_{suffix}"] = froude
                row[f"U_max_m_s_h20_{name}_{suffix}"] = froude * math.sqrt(GRAVITY * DEPTH)
                row[f"h_min_m_U2_{name}_{suffix}"] = factor * REFERENCE_SPEED**2 / (GRAVITY * guide)
        rows.append(row)
    return rows


def draw_envelope(rows):
    figure, axes = plt.subplots(1, 2, figsize=(10.8, 4.8), sharey=True, layout="constrained")
    figure.suptitle("Sensibilidad de la hipótesis de sección constante",
                    fontsize=15, fontweight="bold")
    blockage = column(rows, "epsilon")
    for axis, name, title, color in (
        (axes[0], "entrada", r"(a) Entrada fija · $U=u_0$", BLUE),
        (axes[1], "salida", r"(b) Control por salida · $U=u_4$", TEAL),
    ):
        for guide, line in zip(GUIDES, ("--", "-", "-.")):
            suffix = f"{guide:.0%}".replace("%", "pct")
            values = column(rows, f"Fr_ref_max_{name}_{suffix}")
            axis.plot(blockage, values, color=color, linestyle=line, linewidth=2.1,
                      label=f"Guía del {guide:.0%}".replace("%", " %"))
        axis.set(xlim=(0.0, 1.0), yscale="log", ylim=(0.0004, 10.0), title=title,
                 xlabel=r"Bloqueo, $\epsilon=A/A_c$")
        axis.set_xticks([0.0, 0.2, 0.4, 0.6, 0.8, 1.0])
        axis.grid(color=GRID, linewidth=0.7)
        axis.set_axisbelow(True)
        axis.spines[["top", "right"]].set_visible(False)
        axis.legend(loc="lower left" if name == "entrada" else "upper right", frameon=True)
    axes[0].set_ylabel(r"Froude de referencia límite, $U/\sqrt{gh}$")
    figure.supxlabel("Por debajo de cada curva, el descenso relativo queda dentro de la guía.",
                    fontsize=9.5)
    return figure


def main():
    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "font.size": 10,
        "axes.labelcolor": INK,
        "axes.titlecolor": INK,
        "axes.edgecolor": INK,
        "text.color": INK,
        "xtick.color": INK,
        "ytick.color": INK,
        "svg.fonttype": "none",
        "svg.hashsalt": "garrett-cummins-etapa-4",
    })
    OUTPUT.mkdir(parents=True, exist_ok=True)
    rows = sensitivity_rows()
    write_csv(OUTPUT / "sensibilidad.csv", rows)
    figure = draw_envelope(rows)
    figure.savefig(OUTPUT / "limites-de-descenso.svg", metadata={"Date": None})
    plt.close(figure)


if __name__ == "__main__":
    main()
