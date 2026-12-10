# Etapa 3 · Reproducción de la figura 2 y efecto del bloqueo

La [figura 2 reconstruida](../resultados/etapa-3/figura-2.svg) reproduce los dos paneles del artículo para **control por salida**. La [comparación](../resultados/etapa-3/comparacion.svg) contrasta ese cierre con **velocidad de entrada fija**. En ambos casos se compara la fuerza axial **en el punto de máxima potencia**.

## 1. Reproducción de la figura 2

![Potencia y velocidades normalizadas para control por salida](../resultados/etapa-3/figura-2.svg)

Se evaluó el modelo de la etapa 2 en 199 puntos interiores de bloqueo $\epsilon=A/A_c$, con paso 0,005. Para cada punto se maximizó la potencia a $u_4$ fija mediante la ecuación (R11) de la etapa 1. Los extremos $\epsilon=0$ y $\epsilon=1$ se incorporaron como límites analíticos de las ecuaciones (2.34)–(2.37). El conjunto completo contiene 201 puntos.

| Bloqueo $\epsilon$ | $\beta$ | $\epsilon\beta$ | $u_0/u_4$ | $u_1/u_4$ | $u_3/u_4$ |
|---:|---:|---:|---:|---:|---:|
| 0 (límite) | 0,5926 | 0,0000 | 1,0000 | 0,6667 | 0,3333 |
| 0,20 | 0,4971 | 0,0994 | 0,8621 | 0,6503 | 0,4853 |
| 0,50 | 0,4385 | 0,2192 | 0,7350 | 0,6170 | 0,5379 |
| 0,80 | 0,4028 | 0,3222 | 0,6354 | 0,5915 | 0,5648 |
| 1 (límite) | 0,3849 | 0,3849 | 0,5774 | 0,5774 | 0,5774 |

$\beta=P_{\max}/(\rho A u_4^3/2)$ disminuye entre los límites $16/27$ y $2/(3\sqrt3)$. Con $A_c$ y $u_4$ constantes, la potencia total aumenta porque $\epsilon\beta=P_{\max}/(\rho A_c u_4^3/2)$ crece. En el panel de velocidades las tres curvas convergen a $1/\sqrt3$ cuando el bypass ocupa un área cada vez menor. A bloqueo cero la potencia total tiende a cero, aunque la potencia normalizada por el área del rotor tiene un límite finito. [Datos del barrido](../resultados/etapa-3/figura-2.csv)

## 2. Comparación de potencia y empuje

![Potencia, empuje y descenso relativo de la superficie para ambos cierres](../resultados/etapa-3/comparacion.svg)

Se fijaron $A_c=100\ \mathrm{m^2}$, $h=20\ \mathrm m$, $\rho=1025\ \mathrm{kg/m^3}$ y $g=9{,}81\ \mathrm{m/s^2}$. Se varió el área del rotor $A=\epsilon A_c$. Como base común se escogió $U=2\ \mathrm{m/s}$, velocidad en el límite de bloqueo nulo. El caso de entrada impone $u_0=U$. El de salida impone $u_4=U$ mediante el desnivel $\zeta_0=U^2/(2g)\simeq0{,}2039\ \mathrm m$. Para el mismo bloqueo, las velocidades y la carga óptima pueden diferir porque las condiciones impuestas son distintas.

$$
\widehat P=\frac{P_{\max}}{\frac12\rho A_c U^3},
\qquad
\widehat F=\frac{F_*}{\frac12\rho A_c U^2}.
$$

Se emplean la misma velocidad y la misma área de canal en ambos denominadores. $F_*$ es el empuje evaluado con la carga que maximiza $P$.

| Cierre | Potencia normalizada $\widehat P$ | Empuje normalizado $\widehat F$ |
|---|---|---|
| Entrada fija | $\dfrac{16\epsilon}{27(1-\epsilon)^2}$ | $\dfrac{8\epsilon(1+\epsilon)}{9(1-\epsilon)^2}$ |
| Control por salida | $\epsilon\beta$ | $\epsilon(1-y_*^2)$, con $y_*=u_{3*}/u_4$ |

El barrido de comparación va de $\epsilon=0{,}005$ a $0{,}95$ en incrementos de 0,005. En ese rango, la potencia y el empuje en el óptimo aumentan en ambos cierres. Con $u_0$ fija el caudal total permanece en $A_cU$, y el bypass se acelera con el bloqueo. Con $u_4$ fija, $u_0$ y el caudal total disminuyen, y ambas magnitudes se mantienen finitas. En el límite de cerca completa bajo control por salida, $\widehat P\to2/(3\sqrt3)$ y $\widehat F\to2/3$. [Datos dimensionales y normalizados](../resultados/etapa-3/comparacion.csv)

| Bloqueo | Potencia entrada (kW) | Empuje entrada (kN) | Descenso entrada | Potencia salida (kW) | Empuje salida (kN) | Descenso salida |
|---:|---:|---:|---:|---:|---:|---:|
| 0,20 | 75,93 | 68,33 | 0,79 % | 40,76 | 31,34 | 0,26 % |
| 0,50 | 485,93 | 546,67 | 4,53 % | 89,88 | 72,84 | 0,47 % |
| 0,80 | 4859,26† | 6560,00† | 39,87 % | 132,12 | 111,68 | 0,61 % |

† Valor formal obtenido imponiendo una sección constante en un punto donde el descenso relativo es demasiado grande para respaldar esa aproximación.

## 3. Validez a bloqueo alto

La ecuación (2.33) exige $(z_0-z_4)/h\ll1$. Se marcó un **5 % como guía ilustrativa** para el ejemplo, sin atribuir ese umbral al artículo. Al resolver la igualdad con los parámetros adoptados, el caso de entrada fija cruza la guía en $\epsilon\simeq0{,}5175$. La curva de entrada aparece discontinua por encima de ese valor. Con un 80 % de bloqueo, el descenso en ese cierre llega al **39,87 %** del tirante frente al **0,61 %** con control por salida. Los resultados dependen de la profundidad y la velocidad de referencia elegidas.

En el cierre de salida, $u_4=U$ y $0<u_0\le U$, por lo que el descenso relativo es inferior a $U^2/(2gh)\simeq1{,}02\,\%$ para este ejemplo. Esa comprobación se refiere a la hipótesis de sección constante. La aplicabilidad del cierre por salida depende además de que el desnivel entre las cuencas fije el bypass, como plantea la §2.2.

## 4. Reproducción computacional

~~~sh
python3 -m pip install matplotlib==3.10.8
python3 etapa3.py
python3 -m unittest -v
~~~

El script usa las funciones de la etapa 2 y regenera los CSV y SVG en `resultados/etapa-3/`. Se verificaron los extremos analíticos de la figura 2, los balances en los puntos interiores, las normalizaciones de potencia y empuje y la igualdad con el descenso de referencia en el cruce del 5 %.

Garrett, C. y Cummins, P. (2007). *The efficiency of a turbine in a tidal channel*. Journal of Fluid Mechanics, 588, 243–251. Secciones 2.1–2.2 y figura 2, p. 250. [DOI 10.1017/S0022112007007781](https://doi.org/10.1017/S0022112007007781).
