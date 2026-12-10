/* Garrett y Cummins (2007), ecuaciones 2.5–2.10 y 2.22–2.37. */
const TidalModel = (() => {
  const g = 9.81;

  function optimalWake(blockage) {
    let lower = 1 / 6;
    let upper = 1;
    for (let i = 0; i < 55; i++) {
      const y = (lower + upper) / 2;
      const s = Math.hypot(Math.sqrt(blockage), Math.sqrt(1 - blockage) * y);
      if (1 + y - 3 * y * y - y / s > 0) lower = y;
      else upper = y;
    }
    return (lower + upper) / 2;
  }

  function solve({ scenario, blockage, area, depth, density, reference, load }) {
    if (!(blockage > 0 && blockage < 1) || ![area, depth, density, reference].every(v => Number.isFinite(v) && v > 0)
        || (load !== null && !(load >= 0 && load <= 1)) || !["inlet", "exit"].includes(scenario)) {
      throw new RangeError("Parámetros fuera del dominio del modelo");
    }
    const r = load ?? (scenario === "inlet" ? 1 / 3 : optimalWake(blockage));
    let x = 1, disk = 1, y = 1, upstreamDeficit = 0, wakeDeficit = 0;
    let wakeArea = blockage, u4 = reference;

    if (r < 1 && scenario === "inlet") {
      const discriminant = Math.hypot(Math.sqrt(blockage) * (1 - r), (1 - blockage) * r);
      const delta = r >= blockage
        ? blockage * (1 - r) * (1 + r) / (discriminant + (r - blockage))
        : (blockage - r + discriminant) / (1 - blockage);
      const b = 1 + delta;
      const gap = delta + (1 - r);
      x = 1 / b;
      y = r / b;
      disk = r / (delta + 2 * r) * (1 + y);
      upstreamDeficit = delta / b;
      wakeDeficit = gap / b;
      wakeArea = delta / gap;
      u4 = reference * b;
    } else if (r < 1) {
      y = r;
      const s = Math.hypot(Math.sqrt(blockage), Math.sqrt(1 - blockage) * y);
      x = (1 - blockage + 2 * y + blockage * y * y) / (1 + y + s);
      disk = y * (1 + y) / (s + y);
      wakeArea = blockage * (1 + y) / (s + y);
      upstreamDeficit = (1 - y) * wakeArea;
      wakeDeficit = 1 - y;
    }

    const u0 = scenario === "inlet" ? reference : x * u4;
    const u1 = disk * u4;
    const u3 = y * u4;
    const rotorArea = area * blockage;
    const pressureDrop = 0.5 * density * u4 ** 2 * upstreamDeficit * (1 + x);
    const diskPressure = 0.5 * density * u4 ** 2 * wakeDeficit * (1 + y);
    const force = rotorArea * diskPressure;
    const power = force * u1;
    const drawdown = pressureDrop / (density * g);
    return {
      r, u0, u1, u3, u4, rotorArea, wakeArea, force, power, pressureDrop, diskPressure, drawdown,
      relative: drawdown / depth, cp: power / (0.5 * density * rotorArea * u0 ** 3),
      ct: force / (0.5 * density * rotorArea * u0 ** 2), beta: power / (0.5 * density * rotorArea * u4 ** 3),
      froude: u0 / Math.sqrt(g * depth), flow: area * u0, rotorFlow: rotorArea * u1,
      referencePower: scenario === "inlet" ? force * u0 : null,
      mixingLoss: scenario === "inlet" ? Math.max(0, force * (u0 - u1)) : null,
    };
  }

  return { g, solve };
})();
if (typeof module !== "undefined") module.exports = TidalModel;

