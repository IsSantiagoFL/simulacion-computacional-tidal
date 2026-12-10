# Simulación computacional tidal

Modelamiento físico-matemático e implementación computacional del efecto de bloqueo en turbinas mareomotrices mediante el modelo de Garrett y Cummins (2007).

## Simulador interactivo

El [código de la página](simulador/) permite explorar los dos cierres del modelo, ajustar la carga, comparar gráficas y exportar barridos en CSV. La [guía de edición y pruebas](simulador/README.md) indica qué cambiar en cada archivo y cómo ejecutarlo localmente.

## Etapa 1 · Modelo físico-matemático

[Informe técnico de reconstrucción del modelo](docs/etapa-1-modelo-garrett-cummins.md). Incluye los balances de masa, momento y energía, la optimización a velocidad de entrada fija y con control por salida, y la auditoría de las ecuaciones.

## Etapa 2 · Implementación en Python

- [Guía de la etapa 2 y ejemplos de ejecución](docs/etapa-2-implementacion-python.md)
- [Código del modelo](garrett_cummins.py)
- [Pruebas de verificación](test_garrett_cummins.py)

El script calcula velocidades, empuje, potencia y descenso de superficie para entrada fija y control por salida. Requiere Python 3.10 o posterior y usa la biblioteca estándar.

## Etapa 3 · Figuras y comparación de los escenarios

[Informe, resultados y reproducción](docs/etapa-3-validacion-y-comparacion.md). Incluye la [figura 2 reconstruida](resultados/etapa-3/figura-2.svg) y la [comparación de potencia, empuje y descenso de superficie](resultados/etapa-3/comparacion.svg) al variar el bloqueo.

## Etapa 4 · Sensibilidad del descenso de superficie

[Informe de sensibilidad](docs/etapa-4-sensibilidad.md) y [curvas límite](resultados/etapa-4/limites-de-descenso.svg) para tres guías de descenso relativo al variar el bloqueo, la velocidad y la profundidad.

## Etapa 5 · Informe final

[Informe técnico final](docs/etapa-5-informe-final.md). Integra el modelo, la reproducción de la figura 2, la comparación entre cierres y el análisis de sensibilidad con los datos y scripts del repositorio.
