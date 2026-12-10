# Etapa 2 · Implementación en Python

Se implementó el modelo de disco actuador de Garrett y Cummins (2007) para velocidad de entrada fija y para control por salida. El módulo permite calcular un punto de operación o buscar la carga que maximiza la potencia.

| Archivo | Contenido |
|---|---|
| [`garrett_cummins.py`](../garrett_cummins.py) | Modelo, funciones de cálculo e interfaz de línea de comandos |
| [`test_garrett_cummins.py`](../test_garrett_cummins.py) | 12 pruebas de conservación, límites físicos, potencia máxima y ejecución |

## Ejecución y resultados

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

Los comandos devuelven JSON con velocidades, caudales, áreas, empuje, potencia, coeficientes, saltos de presión y descenso de superficie. En modo `entrada`, incluyen la potencia de referencia y la pérdida por mezcla aguas abajo. Estos campos son `null` en modo `salida`, cuyo cierre se basa en la separación a la salida. El campo `relative_drawdown` reporta $(z_0-z_4)/h$. La aproximación de sección constante requiere que esa razón sea mucho menor que uno (ecuación 2.33 y [§7 del informe de la etapa 1](etapa-1-modelo-garrett-cummins.md#7-condición-de-validez-de-la-sección-constante)).

Los residuos de masa del tubo y del canal están normalizados por $A_c u_4$. Los de momento y energía están normalizados por $\rho A_c u_4^2$ y $\rho A_c u_4^3$, respectivamente. Valores próximos a cero confirman el cierre numérico de los balances del modelo.

| Ejemplo óptimo | Empuje | Potencia | Descenso relativo |
|---|---:|---:|---:|
| Entrada de 2 m/s | 68,33 kN | 75,93 kW | 0,793 % |
| Desnivel entre cuencas de 0,20 m | 30,75 kN | 39,61 kW | 0,257 % |

Para usar el modelo desde Python, importa `Channel`, `fixed_inflow`, `optimal_inflow`, `exit_control` u `optimal_exit` desde `garrett_cummins`. Las funciones devuelven un objeto `Result` con los mismos campos que el JSON.

```sh
python3 -m unittest -v
```

Las pruebas verifican los balances en ambos escenarios, la concordancia de los cierres al evaluar un mismo punto de operación, los máximos de potencia, el límite de Lanchester–Betz y el signo de la caída de presión documentado en la [etapa 1](etapa-1-modelo-garrett-cummins.md#8-auditoría-matemática).

## Cómo se calcula el óptimo

- `entrada` evalúa la solución analítica para $u_3/u_0=1/3$.
- `salida` determina $u_3/u_4$ por bisección en la raíz física de la ecuación (R11) de la etapa 1.

La [derivación de ambas soluciones](etapa-1-modelo-garrett-cummins.md#6-optimización) establece qué velocidad se mantiene fija en cada caso. La [etapa 3](etapa-3-validacion-y-comparacion.md) usa estas funciones para reproducir la figura 2 y comparar los escenarios.
