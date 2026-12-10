# Simulación computacional tidal

Modelamiento físico-matemático e implementación computacional del efecto de bloqueo en turbinas mareomotrices mediante el modelo de Garrett y Cummins (2007).

## Etapa 1 · Modelo físico-matemático

[Informe técnico de reconstrucción del modelo](docs/etapa-1-modelo-garrett-cummins.md). Incluye los balances de masa, momento y energía, la optimización a velocidad de entrada fija y con control por salida, y la auditoría de las ecuaciones.

## Etapa 2 · Implementación en Python

El modelo usa la biblioteca estándar de Python 3.10 o posterior. Desde la raíz del repositorio, ejecuta uno de estos comandos para maximizar la potencia:

```sh
python3 garrett_cummins.py entrada --rotor-area 20 --channel-area 100 --depth 20 --u0 2 --optimize
python3 garrett_cummins.py salida --rotor-area 20 --channel-area 100 --depth 20 --head 0.2 --optimize
```

| Modo | Condición impuesta | Argumento para evaluar una carga dada |
|---|---|---|
| `entrada` | `--u0` en m/s, caso de la §2.1 del artículo | `--wake-ratio` es $u_3/u_0$ |
| `salida` | `--head` en m, desnivel entre cuencas que determina $u_4=\sqrt{2g\zeta_0}$ según la §2.2 | `--wake-ratio` es $u_3/u_4$ |

Usa `--wake-ratio` en lugar de `--optimize` para evaluar un punto entre 0 y 1. Los extremos representan una estela estancada y un disco descargado, respectivamente. El bloqueo debe satisfacer $0<A/A_c<1$. Las áreas se introducen en m² y el tirante de referencia en m. Los valores predeterminados de `--density` y `--gravity` son 1025 kg/m³ y 9,81 m/s².

Los comandos devuelven JSON con velocidades, caudales, áreas, empuje, potencia, coeficientes, saltos de presión y descenso de superficie. En modo `entrada`, incluyen la potencia de referencia y la pérdida por mezcla aguas abajo. Estos campos son `null` en modo `salida`, cuyo cierre se basa en la separación a la salida. El campo `relative_drawdown` reporta $(z_0-z_4)/h$. La aproximación de sección constante requiere que esa razón sea mucho menor que uno (ecuación 2.33 y §7 del informe).

Los residuos de masa del tubo y del canal están normalizados por $A_c u_4$. Los de momento y energía están normalizados por $\rho A_c u_4^2$ y $\rho A_c u_4^3$, respectivamente. Valores próximos a cero confirman el cierre numérico de los balances del modelo.

| Ejemplo óptimo | Empuje | Potencia | Descenso relativo |
|---|---:|---:|---:|
| Entrada de 2 m/s | 68,33 kN | 75,93 kW | 0,793 % |
| Desnivel entre cuencas de 0,20 m | 30,75 kN | 39,61 kW | 0,257 % |

Para usar el modelo desde Python, importa `Channel`, `fixed_inflow`, `optimal_inflow`, `exit_control` u `optimal_exit` desde `garrett_cummins`. Las funciones devuelven un objeto `Result` con los mismos campos que el JSON.

```sh
python3 -m unittest -v
```

Las pruebas verifican los balances en ambos escenarios, la concordancia de los cierres al evaluar un mismo punto de operación, los máximos de potencia, el límite de Lanchester–Betz y el signo de la caída de presión documentado en la etapa 1.

## Etapa 3 · Figuras y comparación de los escenarios

[Informe, resultados y reproducción](docs/etapa-3-validacion-y-comparacion.md). Incluye la [figura 2 reconstruida](resultados/etapa-3/figura-2.svg) y la [comparación de potencia, empuje y descenso de superficie](resultados/etapa-3/comparacion.svg) al variar el bloqueo.

## Etapa 4 · Sensibilidad del descenso de superficie

[Informe de sensibilidad](docs/etapa-4-sensibilidad.md) y [curvas límite](resultados/etapa-4/limites-de-descenso.svg) para tres guías de descenso relativo al variar el bloqueo, la velocidad y la profundidad.

## Etapa 5 · Informe final

[Informe técnico final](docs/etapa-5-informe-final.md). Integra el modelo, la reproducción de la figura 2, la comparación entre cierres y el análisis de sensibilidad con los datos y scripts del repositorio.
