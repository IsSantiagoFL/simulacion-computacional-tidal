"""Modelo de disco actuador de Garrett y Cummins (2007). Entradas y salidas en SI."""

import argparse
from dataclasses import asdict, dataclass
import json
import math


def _positive(name: str, value: float) -> None:
    if not math.isfinite(value) or value <= 0.0:
        raise ValueError(f"{name} debe ser positivo y finito")


def _unit_interval(name: str, value: float) -> None:
    if not 0.0 <= value <= 1.0:
        raise ValueError(f"{name} debe estar entre 0 y 1, inclusive")


@dataclass(frozen=True)
class Channel:
    """Áreas en m², profundidad en m, densidad en kg/m³ y gravedad en m/s²."""

    rotor_area_m2: float
    channel_area_m2: float
    depth_m: float
    density_kg_m3: float = 1025.0
    gravity_m_s2: float = 9.81

    def __post_init__(self) -> None:
        for name, value in vars(self).items():
            _positive(name, value)
        if not 0.0 < self.blockage < 1.0:
            raise ValueError("El bloqueo A/Ac debe satisfacer 0 < A/Ac < 1")

    @property
    def blockage(self) -> float:
        return self.rotor_area_m2 / self.channel_area_m2


@dataclass(frozen=True)
class BalanceResiduals:
    """Entrada menos salida y extracción, en las escalas de canal indicadas."""

    streamtube_mass: float
    channel_mass: float
    axial_momentum: float
    mechanical_energy: float


@dataclass(frozen=True)
class Result:
    scenario: str
    blockage: float
    u0_m_s: float
    u1_m_s: float
    u3_m_s: float
    u4_m_s: float
    a0_m2: float
    a3_m2: float
    a4_m2: float
    total_flow_m3_s: float
    rotor_flow_m3_s: float
    thrust_n: float
    power_w: float
    cp_u0: float
    cp_u4: float
    ct_u0: float
    cd_u0: float
    p0_minus_p4_pa: float
    p1_minus_p2_pa: float
    p5_minus_p4_pa: float | None
    reference_power_w: float | None
    mixing_loss_w: float | None
    upstream_froude: float
    drawdown_m: float
    relative_drawdown: float
    balances: BalanceResiduals


@dataclass(frozen=True)
class _Flow:
    """Velocidades y diferencias de velocidad escaladas por u4."""

    upstream: float
    rotor: float
    wake: float
    upstream_deficit: float
    wake_deficit: float
    wake_area_fraction: float
    bypass_area_fraction: float


def _evaluate(
    channel: Channel, scenario: str, u0: float, u4: float, flow: _Flow
) -> Result:
    """Evalúa (2.5), (2.7)–(2.11), (2.18), (2.20) y (2.33)."""
    blockage = channel.blockage
    upstream = flow.upstream
    rotor = flow.rotor
    wake = flow.wake
    wake_area = flow.wake_area_fraction
    bypass_area = flow.bypass_area_fraction

    # Saltos de presión divididos por rho*u4². Factorizar evita restar cuadrados cercanos.
    bypass_drop = 0.5 * flow.upstream_deficit * (1.0 + upstream)
    rotor_drop = 0.5 * flow.wake_deficit * (1.0 + wake)
    rotor_loading = blockage * rotor_drop
    balances = BalanceResiduals(
        streamtube_mass=math.fsum((blockage * rotor, -wake_area * wake)),
        channel_mass=math.fsum((upstream, -bypass_area, -wake_area * wake)),
        axial_momentum=math.fsum((
            bypass_drop, -rotor_loading, upstream**2, -bypass_area, -wake_area * wake**2
        )),
        mechanical_energy=math.fsum((
            upstream * bypass_drop, 0.5 * upstream**3, -0.5 * bypass_area,
            -0.5 * wake_area * wake**3, -rotor_loading * rotor
        )),
    )

    pressure_scale = channel.density_kg_m3 * u4**2
    thrust = channel.rotor_area_m2 * pressure_scale * rotor_drop
    u1 = rotor * u4
    power = thrust * u1
    drawdown = bypass_drop * u4**2 / channel.gravity_m_s2
    cp_u4 = 2.0 * rotor_drop * rotor
    ct_u0 = 2.0 * rotor_drop / upstream**2

    # El corte 5 de mezcla completa forma parte del cierre con u0 fija.
    reference_power = None
    mixing_loss = None
    pressure_recovery = None
    if scenario == "entrada":
        reference_power = thrust * u0
        mixing_loss = thrust * (u0 - u1)
        pressure_recovery = pressure_scale * flow.upstream_deficit * (upstream - wake)

    area = channel.channel_area_m2
    rotor_flow = channel.rotor_area_m2 * u1
    return Result(
        scenario=scenario,
        blockage=blockage,
        u0_m_s=u0,
        u1_m_s=u1,
        u3_m_s=wake * u4,
        u4_m_s=u4,
        a0_m2=rotor_flow / u0,
        a3_m2=area * wake_area,
        a4_m2=area * bypass_area,
        total_flow_m3_s=area * u0,
        rotor_flow_m3_s=rotor_flow,
        thrust_n=thrust,
        power_w=power,
        cp_u0=cp_u4 / upstream**3,
        cp_u4=cp_u4,
        ct_u0=ct_u0,
        cd_u0=ct_u0 / 2.0,
        p0_minus_p4_pa=pressure_scale * bypass_drop,
        p1_minus_p2_pa=pressure_scale * rotor_drop,
        p5_minus_p4_pa=pressure_recovery,
        reference_power_w=reference_power,
        mixing_loss_w=mixing_loss,
        upstream_froude=u0 / math.sqrt(channel.gravity_m_s2 * channel.depth_m),
        drawdown_m=drawdown,
        relative_drawdown=drawdown / channel.depth_m,
        balances=balances,
    )


def fixed_inflow(channel: Channel, u0_m_s: float, wake_ratio: float) -> Result:
    """Resuelve §2.1 para r=u3/u0, desde estela estancada hasta disco descargado."""
    _positive("u0_m_s", u0_m_s)
    _unit_interval("u3/u0", wake_ratio)
    blockage = channel.blockage
    r = wake_ratio
    if r == 1.0:
        flow = _Flow(1.0, 1.0, 1.0, 0.0, 0.0, blockage, 1.0 - blockage)
        return _evaluate(channel, "entrada", u0_m_s, u0_m_s, flow)

    # Se resuelve (2.22) para delta=u4/u0-1. La forma conjugada conserva
    # diferencias pequeñas cuando el bloqueo o la carga se acercan a cero.
    root_discriminant = math.hypot(math.sqrt(blockage) * (1.0 - r), (1.0 - blockage) * r)
    if r >= blockage:
        delta = blockage * (1.0 - r) * (1.0 + r) / (root_discriminant + (r - blockage))
    else:
        delta = (blockage - r + root_discriminant) / (1.0 - blockage)

    bypass = 1.0 + delta
    speed_gap = delta + (1.0 - r)
    rotor_over_bypass = (r / (delta + 2.0 * r)) * (1.0 + r / bypass)
    flow = _Flow(
        upstream=1.0 / bypass,
        rotor=rotor_over_bypass,
        wake=r / bypass,
        upstream_deficit=delta / bypass,
        wake_deficit=speed_gap / bypass,
        wake_area_fraction=delta / speed_gap,
        bypass_area_fraction=(1.0 - r) / speed_gap,
    )
    return _evaluate(channel, "entrada", u0_m_s, u0_m_s * bypass, flow)


def optimal_inflow(channel: Channel, u0_m_s: float) -> Result:
    """Evalúa el máximo global de §2.1 en r=1/3."""
    return fixed_inflow(channel, u0_m_s, 1.0 / 3.0)


def exit_control(channel: Channel, head_m: float, wake_ratio: float) -> Result:
    """Resuelve §2.2 para y=u3/u4 y u4 fijada por el desnivel entre cuencas."""
    _positive("head_m", head_m)
    _unit_interval("u3/u4", wake_ratio)
    blockage = channel.blockage
    y = wake_ratio
    u4 = math.sqrt(2.0 * channel.gravity_m_s2 * head_m)
    if y == 1.0:
        flow = _Flow(1.0, 1.0, 1.0, 0.0, 0.0, blockage, 1.0 - blockage)
        return _evaluate(channel, "salida", u4, u4, flow)

    s = math.hypot(math.sqrt(blockage), math.sqrt(1.0 - blockage) * y)
    # Forma conjugada de 1+y-s. Las fracciones de área también evitan 0/0 en y=1.
    upstream = (1.0 - blockage + 2.0 * y + blockage * y**2) / (1.0 + y + s)
    wake_area = blockage * (1.0 + y) / (s + y)
    flow = _Flow(
        upstream=upstream,
        rotor=y * (1.0 + y) / (s + y),
        wake=y,
        upstream_deficit=(1.0 - y) * wake_area,
        wake_deficit=1.0 - y,
        wake_area_fraction=wake_area,
        bypass_area_fraction=(1.0 - blockage) * (1.0 + y) / (1.0 + s),
    )
    return _evaluate(channel, "salida", u4 * upstream, u4, flow)


def optimal_exit(channel: Channel, head_m: float) -> Result:
    """Resuelve (R11) por bisección en el intervalo de su raíz física única."""
    _positive("head_m", head_m)
    blockage = channel.blockage
    lower, upper = 1.0 / 6.0, 1.0
    for _ in range(55):
        y = (lower + upper) / 2.0
        s = math.hypot(math.sqrt(blockage), math.sqrt(1.0 - blockage) * y)
        if 1.0 + y - 3.0 * y**2 - y / s > 0.0:
            lower = y
        else:
            upper = y
    return exit_control(channel, head_m, (lower + upper) / 2.0)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest="scenario", required=True)
    for name, speed_option, speed_help, ratio_help in (
        ("entrada", "--u0", "Velocidad aguas arriba en m/s", "Velocidad de estela u3/u0"),
        ("salida", "--head", "Desnivel positivo entre cuencas en m", "Velocidad de estela u3/u4"),
    ):
        mode = modes.add_parser(name)
        mode.add_argument("--rotor-area", type=float, required=True, help="Área del rotor en m²")
        mode.add_argument("--channel-area", type=float, required=True, help="Área del canal en m²")
        mode.add_argument("--depth", type=float, required=True, help="Tirante de referencia en m")
        mode.add_argument("--density", type=float, default=1025.0, help="Densidad en kg/m³")
        mode.add_argument("--gravity", type=float, default=9.81, help="Gravedad en m/s²")
        mode.add_argument(speed_option, type=float, required=True, help=speed_help)
        load = mode.add_mutually_exclusive_group(required=True)
        load.add_argument("--wake-ratio", type=float, help=ratio_help)
        load.add_argument("--optimize", action="store_true", help="Encuentra la máxima potencia")
    args = parser.parse_args()
    try:
        channel = Channel(
            args.rotor_area, args.channel_area, args.depth, args.density, args.gravity
        )
        if args.scenario == "entrada":
            result = (optimal_inflow(channel, args.u0) if args.optimize
                      else fixed_inflow(channel, args.u0, args.wake_ratio))
        else:
            result = (optimal_exit(channel, args.head) if args.optimize
                      else exit_control(channel, args.head, args.wake_ratio))
        print(json.dumps(asdict(result), indent=2, ensure_ascii=False, allow_nan=False))
    except (ValueError, OverflowError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
