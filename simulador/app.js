"use strict";
const $ = id => document.getElementById(id);
const formFields = ["block", "speed", "head", "depth", "area", "load", "density"];
const initial = Object.fromEntries(formFields.map(key => [key, $(key).value]));
const number = (value, digits = 2) => new Intl.NumberFormat("es-PE", { maximumFractionDigits: digits }).format(value);
const fixed = (value, digits) => new Intl.NumberFormat("es-PE", {
  maximumFractionDigits: digits, minimumFractionDigits: digits
}).format(value);
const condition = { inlet: "Entrada fija", exit: "Control por salida" };
const colors = { inlet: "#225ca0", exit: "#168478", u0: "#225ca0", u1: "#a64b22", u3: "#6f52aa", u4: "#168478" };
const metrics = {
  power: { label: "Potencia", unit: "kW", value: point => point.power / 1000 },
  force: { label: "Empuje", unit: "kN", value: point => point.force / 1000 },
  speeds: { label: "Velocidades", unit: "m/s" },
  drop: { label: "Descenso relativo", unit: "%", value: point => point.relative * 100 }
};
const details = [
  ["Caudal total", r => number(r.flow) + " m³/s"],
  ["Caudal por el rotor", r => number(r.rotorFlow) + " m³/s"],
  ["Caída de presión en el disco", r => number(r.diskPressure / 1000, 3) + " kPa"],
  ["Caída de presión de entrada a bypass", r => number(r.pressureDrop / 1000, 3) + " kPa"],
  ["Froude de entrada", r => number(r.froude, 3)],
  ["Coeficiente de potencia referido a u₄", r => number(r.beta, 4)],
  ["Potencia de referencia con mezcla", r => r.referencePower === null ? null : number(r.referencePower / 1000) + " kW"],
  ["Pérdida de potencia por mezcla", r => r.mixingLoss === null ? null : number(r.mixingLoss / 1000) + " kW"]
];
let metric = "power", model, result, chartData, canvasGeometry, hovered = null, pending = false;
const media = matchMedia("(prefers-reduced-motion: reduce)");

function inputs() {
  const scenario = $("scenario").value;
  const manual = document.querySelector('input[name="load-mode"]:checked').value === "manual";
  return {
    scenario, blockage: Number($("block").value) / 100, area: Number($("area").value),
    depth: Number($("depth").value), density: Number($("density").value),
    reference: scenario === "inlet" ? Number($("speed").value) : Math.sqrt(2 * TidalModel.g * Number($("head").value)),
    load: manual ? Number($("load").value) : null,
    guide: Number($("guide").value), view: $("view").value
  };
}

function updateReadout() {
  const { scenario, reference, guide, load } = model;
  $("head-field").hidden = scenario === "inlet";
  $("speed-field").hidden = scenario === "exit";
  $("load-field").hidden = load === null;
  $("load-label").textContent = scenario === "inlet" ? "Relación u₃/u₀" : "Relación u₃/u₄";
  $("block-out").value = number(model.blockage * 100, 0) + " %";
  $("speed-out").value = fixed(Number($("speed").value), 1) + " m/s";
  $("head-out").value = fixed(Number($("head").value), 3) + " m";
  $("depth-out").value = number(model.depth) + " m";
  $("area-out").value = number(model.area) + " m²";
  $("density-out").value = number(model.density) + " kg/m³";
  $("load-out").value = number(result.r, 3);
  $("rotor-area").textContent = number(result.rotorArea) + " m²";
  $("scenario-chip").textContent = condition[scenario];
  $("power-val").textContent = number(result.power / 1000) + " kW";
  $("force-val").textContent = number(result.force / 1000) + " kN";
  $("drop-val").textContent = fixed(result.relative * 100, 2) + " %";
  $("cp-val").textContent = "Cₚ sobre u₀ · " + number(result.cp, 3);
  $("ct-val").textContent = "Cₜ sobre u₀ · " + number(result.ct, 3);
  $("drop-m-val").textContent = fixed(result.drawdown, 3) + " m de descenso";
  for (const speed of ["u0", "u1", "u3", "u4"]) $(speed).textContent = fixed(result[speed], 2) + " m/s";
  const warning = result.relative > guide;
  $("status").classList.toggle("warning", warning);
  $("status").textContent = warning
    ? "El descenso supera la guía del " + number(guide * 100) + " %. Interpreta estos valores como una extrapolación con sección constante."
    : "El descenso queda dentro de la guía ilustrativa del " + number(guide * 100) + " % del tirante.";
  const list = $("details-list");
  list.replaceChildren();
  for (const [label, value] of details) {
    const text = value(result);
    if (text === null) continue;
    const term = document.createElement("dt");
    const item = document.createElement("dd");
    term.textContent = label;
    item.textContent = text;
    list.append(term, item);
  }
  $("plot-description").textContent = model.view === "blockage"
    ? "Área de canal y velocidad de referencia de " + fixed(reference, 2) + " m/s comunes a ambos cierres."
    : "Bloqueo fijo del " + number(model.blockage * 100, 0) + " %. La línea vertical indica la carga actual.";
}

function calculateChart() {
  const isBlockage = model.view === "blockage";
  const compare = isBlockage && metric !== "speeds";
  const selection = isBlockage ? model.blockage : result.r;
  const limit = isBlockage ? Math.min(.95, Math.max(.6, Math.ceil((model.blockage + .05) * 10) / 10)) : 1;
  const lower = isBlockage ? .01 : 0;
  const x = [...new Set([...Array.from({ length: 101 }, (_, i) => lower + (limit - lower) * i / 100), selection])]
    .sort((a, b) => a - b);
  const evaluate = (v, scenario) => TidalModel.solve({ ...model, scenario,
    blockage: isBlockage ? v : model.blockage, load: isBlockage ? model.load : v });
  const primary = x.map(v => evaluate(v, model.scenario));
  const comparison = compare ? x.map(v => evaluate(v, model.scenario === "inlet" ? "exit" : "inlet")) : [];
  const series = metric === "speeds"
    ? [["u0", "Entrada · u₀"], ["u1", "Disco · u₁"], ["u3", "Estela · u₃"], ["u4", "Bypass · u₄"]]
      .map(([key, label]) => ({ label, color: colors[key], data: primary.map(d => d[key]) }))
    : (compare ? ["inlet", "exit"] : [model.scenario]).map(scenario => {
      const points = scenario === model.scenario ? primary : comparison;
      return { label: condition[scenario], color: colors[scenario], data: points.map(metrics[metric].value),
        outside: points.map(point => point.relative > model.guide) };
    });
  const legend = $("legend");
  legend.replaceChildren();
  for (const line of series) {
    const label = document.createElement("span");
    const icon = document.createElement("i");
    icon.style.background = line.color;
    label.append(icon, line.label);
    legend.append(label);
  }
  const notes = [];
  if (metric !== "speeds") notes.push("Trazo discontinuo cuando el descenso supera la guía.");
  if (compare && model.load !== null) notes.push("En carga manual, la relación seleccionada se aplica sobre u₀ en entrada y sobre u₄ en salida.");
  if (!isBlockage) notes.push("La relación de estela es " + (model.scenario === "inlet" ? "u₃/u₀." : "u₃/u₄."));
  $("chart-note").textContent = notes.join(" ");
  return { x, selection, limit, lower, series, primary, comparison, compare };
}

function prepare(canvas) {
  const bounds = canvas.getBoundingClientRect();
  const dpr = Math.min(window.devicePixelRatio || 1, 2);
  const w = bounds.width, h = bounds.height;
  const width = Math.round(w * dpr), height = Math.round(h * dpr);
  if (canvas.width !== width || canvas.height !== height) {
    canvas.width = width;
    canvas.height = height;
  }
  const ctx = canvas.getContext("2d");
  ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  ctx.clearRect(0, 0, w, h);
  return { ctx, w, h };
}

function niceStep(value) {
  const magnitude = 10 ** Math.floor(Math.log10(value));
  return ([1, 2, 2.5, 5, 10].find(n => n >= value / magnitude) ?? 10) * magnitude;
}

function drawChart() {
  const { ctx, w, h } = prepare($("chart"));
  if (w < 100 || h < 74) return;
  const left = w < 450 ? 42 : 54, top = 22, right = w - 12, bottom = h - 26;
  const { x, limit, lower, series, selection } = chartData;
  const values = series.flatMap(line => line.data);
  if (metric === "drop") values.push(model.guide * 100);
  const step = niceStep(Math.max(...values, .01) / 4);
  const max = Math.ceil(Math.max(...values, .01) / step) * step;
  const px = v => left + (v - lower) / (limit - lower) * (right - left);
  const py = v => bottom - v / max * (bottom - top);
  canvasGeometry = { left, right, top, bottom, px, py, width: w };
  ctx.font = "12px system-ui";
  ctx.fillStyle = "#52657b";
  ctx.textAlign = "left";
  ctx.fillText(metrics[metric].label + " (" + metrics[metric].unit + ")", left, 15);
  ctx.textAlign = "right";
  for (let n = 0; n <= Math.round(max / step); n++) {
    const y = n * step, p = py(y);
    ctx.strokeStyle = "#dce6ef";
    ctx.beginPath(); ctx.moveTo(left, p); ctx.lineTo(right, p); ctx.stroke();
    ctx.fillText(number(y, Math.max(2, 1 - Math.floor(Math.log10(step)))), left - 7, p + 4);
  }
  ctx.textAlign = "center";
  for (let i = 0; i <= 5; i++) {
    const v = lower + (limit - lower) * i / 5;
    ctx.fillText(model.view === "blockage" ? number(v * 100, 0) + " %" : number(v, 1), px(v), bottom + 20);
  }
  if (metric === "drop") {
    const y = py(model.guide * 100);
    ctx.strokeStyle = "#aa5a19"; ctx.setLineDash([4, 4]);
    ctx.beginPath(); ctx.moveTo(left, y); ctx.lineTo(right, y); ctx.stroke(); ctx.setLineDash([]);
  }
  for (const line of series) {
    ctx.lineWidth = 2.25;
    ctx.strokeStyle = line.color;
    let first = 0;
    while (first < x.length - 1) {
      const dashed = !!line.outside?.[first + 1];
      ctx.setLineDash(dashed ? [4, 3] : []);
      ctx.beginPath(); ctx.moveTo(px(x[first]), py(line.data[first]));
      let last = first + 1;
      ctx.lineTo(px(x[last]), py(line.data[last]));
      while (last < x.length - 1 && !!line.outside?.[last + 1] === dashed) {
        last++;
        ctx.lineTo(px(x[last]), py(line.data[last]));
      }
      ctx.stroke();
      first = last;
    }
    ctx.setLineDash([]);
  }
  ctx.strokeStyle = "#6c8298"; ctx.lineWidth = 1; ctx.setLineDash([3, 3]);
  ctx.beginPath(); ctx.moveTo(px(selection), top); ctx.lineTo(px(selection), bottom); ctx.stroke();
  ctx.setLineDash([]);
  const index = hovered ?? x.indexOf(selection);
  if (index >= 0) {
    for (const line of series) {
      ctx.beginPath(); ctx.arc(px(x[index]), py(line.data[index]), 4, 0, Math.PI * 2);
      ctx.fillStyle = line.color; ctx.fill(); ctx.strokeStyle = "white"; ctx.stroke();
    }
  }
}

function showPoint(index) {
  hovered = index;
  drawChart();
  const { x, series } = chartData;
  const value = model.view === "blockage" ? number(x[index] * 100, 1) + " % de bloqueo"
    : "Relación de estela · " + number(x[index], 3);
  const tip = $("tooltip");
  tip.textContent = [value, ...series.map(s => s.label + " · " + number(s.data[index], 2) + " " + metrics[metric].unit)].join("\n");
  tip.hidden = false;
  tip.style.left = Math.max(4, Math.min(canvasGeometry.width - tip.offsetWidth - 4, canvasGeometry.px(x[index]) + 9)) + "px";
  tip.style.top = "23px";
}

function drawFlow(time) {
  if (!result) return;
  const { ctx, w, h } = prepare($("flow"));
  const margin = Math.max(17, w * .05), far = w - margin, turbine = w * .42;
  if (w < 100 || h < 28) return;
  const showLabels = h >= 70;
  const center = h * (showLabels ? .55 : .5), half = h * (showLabels ? .28 : .40);
  const rotor = half * model.blockage, wake = half * result.wakeArea;
  const header = Math.max(12, center - half - 8);
  ctx.fillStyle = "#143046";
  ctx.fillRect(margin, center - half, far - margin, 2 * half);
  ctx.save();
  ctx.beginPath(); ctx.rect(margin, center - half, far - margin, 2 * half); ctx.clip();
  ctx.beginPath(); ctx.moveTo(turbine, center - rotor);
  ctx.bezierCurveTo(turbine + w * .15, center - rotor, w * .65, center - wake, far, center - wake);
  ctx.lineTo(far, center + wake);
  ctx.bezierCurveTo(w * .65, center + wake, turbine + w * .15, center + rotor, turbine, center + rotor);
  ctx.closePath(); ctx.fillStyle = "#254f78"; ctx.fill();
  ctx.strokeStyle = "#507ea6"; ctx.lineWidth = 1; ctx.stroke();
  const velocityScale = Math.max(result.u4, result.u0, .1);
  for (let i = 0; i < 100; i++) {
    const lane = ((i * 29) % 97) / 97 * 2 - 1;
    const downstreamSpeed = Math.abs(lane) < result.wakeArea ? result.u3 : result.u4;
    const initialPosition = ((i * .6180339887) % 1) * (far - margin);
    const isWake = Math.abs(lane) < result.wakeArea;
    const traveled = media.matches ? 0 : time * .001 * (11 + 54 * downstreamSpeed / velocityScale);
    const x = margin + (initialPosition + traveled) % (far - margin);
    const y = center + lane * half;
    ctx.fillStyle = x > turbine && isWake ? "#96c6ff" : "#66d7c9";
    ctx.globalAlpha = .35 + (i % 4) * .14;
    ctx.fillRect(x, y, i % 3 === 0 ? 5 : 2.8, 1.4);
  }
  ctx.restore();
  ctx.strokeStyle = "#7296ad"; ctx.lineWidth = 1.2;
  for (const pos of [center - half, center + half]) {
    ctx.beginPath(); ctx.moveTo(margin, pos); ctx.lineTo(far, pos); ctx.stroke();
  }
  ctx.strokeStyle = "#62eee0"; ctx.lineWidth = 4.2; ctx.lineCap = "round";
  ctx.beginPath(); ctx.moveTo(turbine, center - Math.max(2, rotor)); ctx.lineTo(turbine, center + Math.max(2, rotor)); ctx.stroke();
  if (!showLabels) return;
  ctx.font = "650 11px system-ui"; ctx.textAlign = "left"; ctx.fillStyle = "#d2e5f4";
  ctx.fillText("Entrada", margin, header);
  ctx.textAlign = "center"; ctx.fillStyle = "#82eee2"; ctx.fillText("Rotor", turbine, header);
  ctx.textAlign = "right"; ctx.fillStyle = "#d2e5f4"; ctx.fillText("Estela y bypass", far, header);
  ctx.fillStyle = "#b5cfe8"; ctx.font = "12px system-ui"; ctx.textAlign = "center";
  ctx.fillText(number(model.blockage * 100, 0) + " % de bloqueo", turbine, center + half + Math.min(16, h * .14));
}

function update() {
  pending = false;
  model = inputs();
  result = TidalModel.solve(model);
  updateReadout();
  chartData = calculateChart();
  hovered = null;
  $("tooltip").hidden = true;
  drawChart();
  drawFlow(performance.now());
}

function schedule() {
  if (!pending) {
    pending = true;
    requestAnimationFrame(update);
  }
}

function exportCsv() {
  const label = model.view === "blockage" ? "bloqueo_A_Ac" : (model.scenario === "inlet" ? "carga_u3_u0" : "carga_u3_u4");
  const fields = ["u0","u1","u3","u4","power","force","relative","drawdown","flow","rotorArea"];
  const units = ["u0_m_s","u1_m_s","u3_m_s","u4_m_s","potencia_W","empuje_N","descenso_relativo","descenso_m","caudal_m3_s","area_rotor_m2"];
  const { x, primary, comparison, compare } = chartData;
  const other = model.scenario === "inlet" ? "exit" : "inlet";
  const headers = [label, ...units.map(field => model.scenario + "_" + field),
    ...(compare ? units.map(field => other + "_" + field) : [])];
  const rows = x.map((value, index) => [
    value, ...fields.map(field => primary[index][field]),
    ...(compare ? fields.map(field => comparison[index][field]) : [])
  ].map(v => Number(v.toPrecision(11))).join(","));
  const csv = new Blob([[headers.join(","), ...rows].join("\n") + "\n"], { type: "text/csv;charset=utf-8" });
  const url = URL.createObjectURL(csv);
  const link = document.createElement("a");
  link.href = url;
  link.download = "barrido-mareomotriz.csv";
  link.click();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}

for (const key of formFields) $(key).addEventListener("input", schedule);
for (const key of ["scenario", "view", "guide"]) $(key).addEventListener("change", schedule);
for (const radio of document.querySelectorAll('input[name="load-mode"]')) radio.addEventListener("change", () => {
  if (radio.checked && radio.value === "manual") $("load").value = result.r;
  schedule();
});
for (const button of document.querySelectorAll("[data-metric]")) button.addEventListener("click", () => {
  metric = button.dataset.metric;
  for (const item of document.querySelectorAll("[data-metric]")) item.setAttribute("aria-pressed", String(item === button));
  schedule();
});
$("reset").addEventListener("click", () => {
  for (const [key, value] of Object.entries(initial)) $(key).value = value;
  $("scenario").value = "inlet"; $("guide").value = ".05"; $("view").value = "blockage";
  document.querySelector('input[name="load-mode"][value="optimal"]').checked = true;
  document.querySelector('[data-metric="power"]').click();
});
$("chart").addEventListener("pointermove", event => {
  const x = event.clientX - $("chart").getBoundingClientRect().left;
  if (x < canvasGeometry.left || x > canvasGeometry.right) return;
  let best = 0;
  for (let i = 1; i < chartData.x.length; i++) {
    if (Math.abs(canvasGeometry.px(chartData.x[i]) - x) < Math.abs(canvasGeometry.px(chartData.x[best]) - x)) best = i;
  }
  if (best !== hovered) showPoint(best);
});
function hidePoint() { hovered = null; $("tooltip").hidden = true; drawChart(); }
$("chart").addEventListener("pointerleave", hidePoint);
$("chart").addEventListener("blur", hidePoint);
$("chart").addEventListener("keydown", event => {
  if (!["ArrowLeft", "ArrowRight", "Escape"].includes(event.key)) return;
  if (event.key === "Escape") return hidePoint();
  event.preventDefault();
  const index = hovered ?? chartData.x.indexOf(chartData.selection);
  showPoint(Math.max(0, Math.min(chartData.x.length - 1, index + (event.key === "ArrowRight" ? 1 : -1))));
});
$("export").addEventListener("click", exportCsv);
$("open-advanced").addEventListener("click", () => $("advanced-dialog").showModal());
$("open-details").addEventListener("click", () => $("details-dialog").showModal());
for (const button of document.querySelectorAll("[data-panel]")) {
  if (button.tagName !== "BUTTON") continue;
  button.addEventListener("click", () => {
    $("workspace").dataset.panel = button.dataset.panel;
    for (const tab of document.querySelectorAll(".mobile-tabs button")) {
      tab.setAttribute("aria-pressed", String(tab === button));
    }
    schedule();
  });
}
const resize = new ResizeObserver(schedule);
resize.observe($("chart"));
resize.observe($("flow"));
update();
let previousFrame = 0;
function animate(time) {
  if (!media.matches && !document.hidden && time - previousFrame >= 45) {
    drawFlow(time);
    previousFrame = time;
  }
  requestAnimationFrame(animate);
}
requestAnimationFrame(animate);
