# Efecto del bloqueo en turbinas mareomotrices

**Reconstrucción matemática e implementación del modelo de Garrett y Cummins (2007)**

## Resumen

Se estudió cómo el bloqueo geométrico modifica la potencia mecánica extraíble y el empuje axial de una turbina mareomotriz ideal en un canal. Se reconstruyeron los balances del modelo de Garrett y Cummins (2007), se implementaron sus dos condiciones de operación y se reprodujo la figura 2 del artículo. Con velocidad de entrada fija, el coeficiente máximo de potencia referido al área del rotor crece como $(1-\epsilon)^{-2}$, donde $\epsilon$ es la fracción de la sección del canal ocupada por el rotor. Con control por salida, el coeficiente referido al rotor disminuye de $0{,}5926$ a $0{,}3849$, aunque la potencia total aumenta a medida que el rotor ocupa más área. Para una profundidad de 20 m, una velocidad de referencia de 2 m/s y un bloqueo del 80 %, el descenso relativo de la superficie es del 39,87 % con entrada fija y del 0,61 % con control por salida. La magnitud del primer descenso invalida la aproximación de sección constante en ese punto. La respuesta al bloqueo depende, por tanto, de qué velocidad queda impuesta y de cuánto cambia el nivel de agua.

**Palabras clave** · Energía mareomotriz, bloqueo, disco actuador, empuje, potencia, canal abierto.

## 1. Pregunta y objetivo

¿Cómo afecta el bloqueo a la potencia máxima y al empuje de una turbina mareomotriz ideal cuando se fija la velocidad de entrada o cuando el desnivel fija la velocidad del bypass? El objetivo es calcular ambos efectos bajo una escala de comparación común y evaluar si el descenso de la superficie es compatible con la hipótesis de sección constante. El empuje se evalúa siempre **en la carga que maximiza la potencia**.

## 2. Modelo y metodología

### 2.1 Sistema y balances

El modelo considera un canal de sección $A_c$ y un disco actuador de área $A$, con bloqueo $\epsilon=A/A_c$. La corriente es estacionaria, de densidad uniforme $\rho$, con velocidad $u_0$ aguas arriba. Una parte del caudal cruza el disco a velocidad $u_1$ y forma una estela de velocidad $u_3$ y área $A_3$. El resto circula por el bypass a velocidad $u_4$. En la sección de la estela establecida, la estela y el bypass comparten la misma presión modificada. El modelo desprecia la rotación de la estela y representa el rotor por una caída de presión localizada. El [esquema y la derivación completa](etapa-1-modelo-garrett-cummins.md) documentan estas hipótesis.

$$
A_0u_0=Au_1=A_3u_3,\qquad
A_cu_0=(A_c-A_3)u_4+A_3u_3.
$$

Las primeras igualdades conservan el caudal del tubo que cruza el disco. La última conserva el caudal de toda la sección. El balance axial de cantidad de movimiento y Bernoulli, aplicado por ramas fuera del disco, dan las ecuaciones (2.8)–(2.10) del artículo, aquí con la densidad en SI.

$$
u_1=\frac{u_3(u_4+u_3)}{u_4+2u_3-u_0},\qquad
F=\tfrac12\rho A(u_4^2-u_3^2),\qquad P=Fu_1.
$$

$F$ es la fuerza axial del fluido sobre el disco. $P$ es la potencia mecánica ideal extraída. La velocidad del bypass se relaciona con el caudal total y la carga mediante la cuadrática (2.22).

### 2.2 Condiciones de operación

| Condición | Variable fijada | Cómo se obtiene el máximo |
|---|---|---|
| Entrada fija (§2.1) | Se impone $u_0$. El caudal total permanece en $A_cu_0$. | Se varía $u_3/u_0$. El máximo global ocurre en $u_{3*}=u_0/3$. |
| Control por salida (§2.2) | Se impone $u_4=\sqrt{2g\zeta_0}$, donde $\zeta_0$ es el desnivel entre cuencas. El caudal del canal responde al bloqueo. | Se varía $y=u_3/u_4$. El máximo se obtiene resolviendo la ecuación escalar de estacionariedad en la rama física. |

En entrada fija, la forma cerrada del óptimo da

$$
\frac{u_{1*}}{u_0}=\frac{2}{3(1+\epsilon)},\qquad
\frac{u_{4*}}{u_0}=\frac{3+\epsilon}{3(1-\epsilon)},\qquad
\frac{P_{\max}}{\tfrac12\rho A u_0^3}=\frac{16}{27(1-\epsilon)^2}.
$$

El bypass se acelera a medida que aumenta el bloqueo. En control por salida, se define $s=\sqrt{\epsilon+(1-\epsilon)y^2}$. El óptimo interior satisface $1+y_*-3y_*^2-y_*/s_*=0$. Entonces $u_{0*}/u_4=1+y_*-s_*$ y $u_{1*}/u_4=y_*(1+y_*)/(s_*+y_*)$. El programa usa bisección para calcular $y_*$ y obtiene potencia y empuje con los balances anteriores. [Implementación en Python](../garrett_cummins.py)

### 2.3 Diseño de los barridos

Para reproducir la figura 2 se evaluó el caso de salida en 199 bloqueos interiores, con paso 0,005. Se añadieron los límites analíticos $\epsilon=0$ y $\epsilon=1$. Para comparar ambos cierres se usaron 190 puntos, de $\epsilon=0{,}005$ a $0{,}95$, variando el área del rotor y manteniendo el área del canal en $100\ \mathrm{m^2}$. Se fijaron una profundidad de $20\ \mathrm m$, una densidad de $1025\ \mathrm{kg/m^3}$ y $g=9{,}81\ \mathrm{m/s^2}$.

La comparación usa una velocidad de referencia común $U=2\ \mathrm{m/s}$, que coincide con la velocidad en el límite sin bloqueo. El cierre de entrada usa $u_0=U$. El de salida usa $u_4=U$, equivalente a $\zeta_0\simeq0{,}2039\ \mathrm m$. Las escalas comunes de potencia y empuje son $\tfrac12\rho A_cU^3$ y $\tfrac12\rho A_cU^2$, respectivamente.

## 3. Resultados

### 3.1 Reproducción de la figura 2

![Reproducción de la figura 2 de Garrett y Cummins](../resultados/etapa-3/figura-2.svg)

*Figura 1. Reproducción numérica de la figura 2 del artículo. El panel izquierdo muestra potencia normalizada y el derecho muestra velocidades normalizadas por el bypass.*

Con control por salida, el coeficiente de potencia referido al rotor, $\beta=P_{\max}/(\tfrac12\rho A u_4^3)$, disminuye de $16/27$ a $2/(3\sqrt3)$ al pasar del límite de bloqueo nulo al de bloqueo unitario. El coeficiente referido al canal, $\epsilon\beta$, aumenta de 0 a $2/(3\sqrt3)$. Para un bloqueo próximo a uno, las tres velocidades normalizadas convergen a $1/\sqrt3$. Los extremos coinciden con las expresiones analíticas del artículo. [CSV de la figura 2](../resultados/etapa-3/figura-2.csv)

### 3.2 Potencia y empuje con una referencia común

![Comparación de la potencia, el empuje y el descenso de la superficie libre](../resultados/etapa-3/comparacion.svg)

*Figura 2. Resultados en el punto de máxima potencia de cada cierre. La línea discontinua de entrada fija indica que el descenso supera la guía ilustrativa del 5 %.*

En las escalas definidas en §2.3, la potencia máxima y el empuje en esa carga están dados por

| Condición | Potencia normalizada | Empuje normalizado |
|---|---:|---:|
| Entrada fija | $\dfrac{16\epsilon}{27(1-\epsilon)^2}$ | $\dfrac{8\epsilon(1+\epsilon)}{9(1-\epsilon)^2}$ |
| Control por salida | $\epsilon\beta$ | $\epsilon(1-y_*^2)$ |

En el barrido aumentan tanto la potencia como el empuje al crecer el bloqueo. Con entrada fija crecen con rapidez porque el bypass acelera mientras se mantiene el caudal total. Con control por salida, la potencia y el empuje normalizados tienden a los límites finitos $2/(3\sqrt3)$ y $2/3$, respectivamente.

| Bloqueo | Potencia entrada (kW) | Empuje entrada (kN) | Descenso entrada | Potencia salida (kW) | Empuje salida (kN) | Descenso salida |
|---:|---:|---:|---:|---:|---:|---:|
| 20 % | 75,93 | 68,33 | 0,79 % | 40,76 | 31,34 | 0,26 % |
| 50 % | 485,93 | 546,67 | 4,53 % | 89,88 | 72,84 | 0,47 % |
| 80 % | 4 859,26† | 6 560,00† | 39,87 % | 132,12 | 111,68 | 0,61 % |

† Extrapolación formal. El descenso calculado en esta fila es demasiado grande para sostener el supuesto de sección constante con entrada fija. [CSV de la comparación](../resultados/etapa-3/comparacion.csv)

### 3.3 Sensibilidad de la sección constante

![Sensibilidad del descenso relativo con el bloqueo y el Froude de referencia](../resultados/etapa-4/limites-de-descenso.svg)

*Figura 3. Froude de referencia en el que se alcanza cada guía de descenso. El área bajo una curva corresponde a descensos menores que la guía indicada.*

$$
\frac{z_0-z_4}{h}=K(\epsilon)\frac{U^2}{gh},\qquad
K_{\rm entrada}=\frac{4\epsilon(3-\epsilon)}{9(1-\epsilon)^2},\qquad
K_{\rm salida}=\frac12\left[1-\left(\frac{u_{0*}}{u_4}\right)^2\right].
$$

A bloqueo fijo, la magnitud del descenso relativo crece con el cuadrado de la velocidad de referencia y disminuye en proporción inversa a la profundidad. Con entrada fija a $2\ \mathrm{m/s}$, duplicar la profundidad de 20 a 40 m desplaza el cruce de la guía del 5 % desde un bloqueo del 51,75 % hasta uno del 63,18 %. El 5 % se eligió como referencia ilustrativa de lectura. El artículo expresa su condición como un descenso mucho menor que el tirante. [CSV de sensibilidad](../resultados/etapa-4/sensibilidad.csv)

## 4. Discusión y alcance

**El efecto del bloqueo depende de la condición hidráulica impuesta.** Fijar $u_0$ obliga a mantener el caudal a medida que crece el rotor. Eso aumenta la velocidad del bypass y el salto de presión que sostiene el empuje. Fijar $u_4$ mediante el desnivel permite que disminuyan $u_0$ y el caudal total del canal. La potencia sigue creciendo porque la fracción de sección aprovechada aumenta, aunque la potencia por unidad de área de rotor disminuye a $u_4$ fija.

**La normalización explica por qué un coeficiente puede superar la unidad.** En entrada fija, el denominador $\rho A u_0^3/2$ es el flujo cinético asociado a una sección de área igual al rotor. El confinamiento altera las presiones y el balance de energía de toda la sección del canal. Ese cociente, por tanto, no equivale al rendimiento de conversión respecto del total de energía mecánica disponible. El límite de Lanchester–Betz $16/27$ se recupera al tender el bloqueo a cero.

**El descenso de la superficie es una comprobación de consistencia del propio modelo.** El cálculo usa $p_0-p_4=\rho(u_4^2-u_0^2)/2$. La primera igualdad impresa de (2.31) invierte el signo de ese salto respecto de Bernoulli, de la ecuación (2.5) y del descenso descrito por los autores. La etapa 1 deja constancia del signo publicado y de la expresión usada en la implementación. A bloqueo alto, la predicción de entrada fija puede salir del régimen de sección constante antes de que sea razonable interpretar su potencia calculada como un recurso disponible.

Los resultados corresponden a un disco ideal, un flujo estacionario y secciones con perfiles simplificados. Su aplicación a un emplazamiento exige establecer el cierre que representa su hidráulica y considerar cómo cambian el caudal, la superficie libre y las pérdidas a lo largo del ciclo mareal. La reconstrucción de la figura y las pruebas verifican la implementación y la consistencia interna. La capacidad predictiva para un canal real requeriría contrastar el modelo con mediciones o con una simulación independiente de ese canal.

## 5. Conclusiones

1. A velocidad de entrada fija, la carga óptima conserva $u_{3*}/u_0=1/3$ para todo $0<\epsilon<1$. El incremento de potencia y empuje calculado depende del salto de presión que hace posible sostener el caudal impuesto.
2. Con control por salida, el efecto del bloqueo se reparte entre un rotor de mayor área y una reducción del caudal del canal. La potencia total aumenta mientras disminuye el coeficiente referido al área del rotor.
3. La divergencia formal a entrada fija cerca del bloqueo completo debe examinarse junto con el descenso relativo de la superficie. En el caso comparativo, a 80 % de bloqueo ese descenso llega al 39,87 % con entrada fija y al 0,61 % con control por salida.
4. El cociente $U^2/(gh)$ permite trasladar el análisis de sensibilidad entre profundidades y velocidades para un mismo bloqueo y cierre. Las curvas de las guías del 1 %, 5 % y 10 % cuantifican el cambio geométrico calculado y sirven para delimitar la interpretación de la potencia.

## 6. Reproducibilidad

Desde la raíz del repositorio, con Python 3.10 o posterior:

~~~sh
python3 -m pip install matplotlib==3.10.8
python3 -m unittest -v
python3 etapa3.py
python3 etapa4.py
~~~

Las 12 pruebas verifican los balances, los extremos físicos y la concordancia entre cierres para un mismo punto de operación. El barrido de sensibilidad añade la comprobación de 1194 combinaciones de bloqueo, cierre y guía. Los generadores reconstruyen los CSV y SVG enlazados en el informe.

| Material | Contenido |
|---|---|
| [Etapa 1](etapa-1-modelo-garrett-cummins.md) | Derivación, condiciones de optimalidad y auditoría de las ecuaciones originales |
| [Etapa 2](../README.md#etapa-2--implementación-en-python) | Ejemplos de ejecución, unidades y salidas del modelo |
| [Etapa 3](etapa-3-validacion-y-comparacion.md) | Reproducción de la figura 2 y diseño del barrido comparativo |
| [Etapa 4](etapa-4-sensibilidad.md) | Sensibilidad y expresiones para velocidad, profundidad y bloqueo límite |

## Referencia

Garrett, C. y Cummins, P. (2007). *The efficiency of a turbine in a tidal channel*. **Journal of Fluid Mechanics, 588**, 243–251. [DOI 10.1017/S0022112007007781](https://doi.org/10.1017/S0022112007007781).
