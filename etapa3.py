"""Genera la figura 2 de Garrett y Cummins (2007) y el barrido comparativo."""

import csv
import math
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, MultipleLocator

from garrett_cummins import Channel, optimal_exit, optimal_inflow


CHANNEL_AREA = 100.0
DEPTH = 20.0
DENSITY = 1025.0
GRAVITY = 9.81
REFERENCE_SPEED = 2.0
REFERENCE_HEAD = REFERENCE_SPEED**2 / (2.0 * GRAVITY)
DRAWDOWN_GUIDE = 0.05
GRID_DIVISIONS = 200
COMPARISON_LIMIT = 0.95
OUTPUT = Path(__file__).resolve().parent / "resultados" / "etapa-3"

BLUE = "#184d78"
TEAL = "#087d72"
ORANGE = "#a44d24"
INK = "#223244"
GRID = "#dbe3ea"


def geometry(blockage):
    return Channel(CHANNEL_AREA * blockage, CHANNEL_AREA, DEPTH, DENSITY, GRAVITY)


def figure2_data():
    """Muestrea la §2.2, con los límites analíticos en los extremos."""
    fields = ("epsilon", "beta", "epsilon_beta", "u0_u4", "u1_u4", "u3_u4")
    betz = 16.0 / 27.0
    rows = [dict(zip(fields, (0.0, betz, 0.0, 1.0, 2.0 / 3.0, 1.0 / 3.0)))]
    for index in range(1, GRID_DIVISIONS):
        eps = index / GRID_DIVISIONS
        result = optimal_exit(geometry(eps), REFERENCE_HEAD)
        values = (
            eps, result.cp_u4, eps * result.cp_u4, result.u0_m_s / result.u4_m_s,
            result.u1_m_s / result.u4_m_s, result.u3_m_s / result.u4_m_s,
        )
        rows.append(dict(zip(fields, values)))
    speed_limit = 1.0 / math.sqrt(3.0)
    beta_limit = 2.0 / (3.0 * math.sqrt(3.0))
    rows.append(dict(zip(fields, (1.0, beta_limit, beta_limit, *(speed_limit,) * 3))))
    return rows


def comparison_data():
    """Usa la misma velocidad de referencia sin turbina en los dos cierres."""
    force_scale = 0.5 * DENSITY * CHANNEL_AREA * REFERENCE_SPEED**2
    power_scale = force_scale * REFERENCE_SPEED
    rows = []
    for index in range(1, round(COMPARISON_LIMIT * GRID_DIVISIONS) + 1):
        eps = index / GRID_DIVISIONS
        channel = geometry(eps)
        entrance = optimal_inflow(channel, REFERENCE_SPEED)
        exit_flow = optimal_exit(channel, REFERENCE_HEAD)
        row = {"epsilon": eps}
        for name, result in (("entrada", entrance), ("salida", exit_flow)):
            row.update({
                f"potencia_{name}_W": result.power_w,
                f"empuje_{name}_N": result.thrust_n,
                f"potencia_{name}_normalizada": result.power_w / power_scale,
                f"empuje_{name}_normalizado": result.thrust_n / force_scale,
                f"descenso_relativo_{name}": result.relative_drawdown,
            })
        rows.append(row)
    return rows


def guide_blockage():
    """Resuelve (2.33), en igualdad, para el descenso ilustrativo elegido."""
    b = math.sqrt(1.0 + 2.0 * DRAWDOWN_GUIDE * GRAVITY * DEPTH / REFERENCE_SPEED**2)
    return 3.0 * (b - 1.0) / (3.0 * b + 1.0)


def write_csv(path, rows):
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({key: format(value, ".12g") for key, value in row.items()})


def column(rows, key):
    return [row[key] for row in rows]


def style_axis(axis, limit, step):
    axis.set_xlim(0.0, limit)
    axis.set_xlabel(r"Bloqueo, $\epsilon=A/A_c$")
    axis.xaxis.set_major_locator(MultipleLocator(step))
    axis.grid(color=GRID, linewidth=0.7)
    axis.set_axisbelow(True)
    axis.spines[["top", "right"]].set_visible(False)


def draw_figure2(rows):
    figure, (power, speeds) = plt.subplots(1, 2, figsize=(10.8, 4.7), layout="constrained")
    figure.suptitle("Garrett y Cummins (2007) · Reproducción de la figura 2",
                    fontsize=15, fontweight="bold")
    eps = column(rows, "epsilon")
    power.plot(eps, column(rows, "beta"), color=BLUE, linewidth=2.3,
               label=r"$\beta=P_{\max}/(\frac{1}{2}\rho A u_4^3)$")
    power.plot(eps, column(rows, "epsilon_beta"), color=TEAL, linewidth=2.3,
               linestyle="--", label=r"$\epsilon\beta=P_{\max}/(\frac{1}{2}\rho A_c u_4^3)$")
    power.set(title="(a) Potencia normalizada", ylabel="Coeficiente", ylim=(0, 0.63))
    power.legend(loc="lower right", frameon=True)

    for key, label, color, line in (
        ("u0_u4", r"Entrada, $u_0/u_4$", BLUE, "-"),
        ("u1_u4", r"Disco, $u_1/u_4$", ORANGE, "-."),
        ("u3_u4", r"Estela, $u_3/u_4$", TEAL, "--"),
    ):
        speeds.plot(eps, column(rows, key), color=color, linestyle=line,
                    linewidth=2.3, label=label)
    speeds.set(title="(b) Velocidades normalizadas", ylabel=r"Velocidad relativa a $u_4$",
               ylim=(0.2, 1.03))
    speeds.legend(loc="upper right", frameon=True)

    for axis in (power, speeds):
        style_axis(axis, 1.0, 0.2)
    return figure


def draw_comparison(rows):
    fig, (power, thrust, drawdown) = plt.subplots(
        1, 3, figsize=(12.8, 4.8), layout="constrained"
    )
    fig.suptitle("Efecto del bloqueo en el punto de máxima potencia",
                 fontsize=15, fontweight="bold")
    eps = column(rows, "epsilon")
    cutoff = guide_blockage()
    settings = (
        (power, "potencia_{}_normalizada", "Potencia", r"$P_{\max}/(\frac{1}{2}\rho A_c U^3)$"),
        (thrust, "empuje_{}_normalizado", "Empuje", r"$F_*/(\frac{1}{2}\rho A_c U^2)$"),
        (drawdown, "descenso_relativo_{}", "Descenso de la superficie", r"$(z_0-z_4)/h$"),
    )
    below = sum(epsilon < cutoff for epsilon in eps)
    for axis, key, title, ylabel in settings:
        inlet = column(rows, key.format("entrada"))
        outlet = column(rows, key.format("salida"))
        axis.plot(eps, outlet, color=TEAL, linewidth=2.2, label=r"Salida con $u_4=U$")
        axis.plot(eps[:below], inlet[:below], color=BLUE, linewidth=2.2,
                  label=r"Entrada con $u_0=U$")
        axis.plot(eps[below-1:], inlet[below-1:], color=BLUE, linewidth=1.9, linestyle="--",
                  label="Entrada por encima de la guía")
        axis.axvline(cutoff, color=ORANGE, linestyle=":", linewidth=1)
        style_axis(axis, COMPARISON_LIMIT, 0.2)
        axis.set(title=title, ylabel=ylabel, yscale="log")
    drawdown.axhline(DRAWDOWN_GUIDE, color=ORANGE, linestyle=":", linewidth=1)
    drawdown.yaxis.set_major_formatter(FuncFormatter(lambda value, _: f"{100 * value:g} %"))
    drawdown.text(0.025, DRAWDOWN_GUIDE * 1.23, "Guía ilustrativa del 5 %", color=ORANGE)
    power.legend(loc="upper left", fontsize=8.5)
    fig.supxlabel(r"$U=2\ \mathrm{m/s}$ y $h=20\ \mathrm{m}$ · Escalas verticales logarítmicas",
                  fontsize=9.5)
    return fig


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
        "svg.hashsalt": "garrett-cummins-etapa-3",
    })
    OUTPUT.mkdir(parents=True, exist_ok=True)
    for name, rows, draw in (
        ("figura-2", figure2_data(), draw_figure2),
        ("comparacion", comparison_data(), draw_comparison),
    ):
        write_csv(OUTPUT / f"{name}.csv", rows)
        figure = draw(rows)
        figure.savefig(OUTPUT / f"{name}.svg", metadata={"Date": None})
        plt.close(figure)


if __name__ == "__main__":
    main()
