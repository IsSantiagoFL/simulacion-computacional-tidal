# Etapa 4 · Sensibilidad de la hipótesis de sección constante

Se estudia cómo varía el descenso de la superficie libre con el bloqueo, la velocidad de referencia y la profundidad. Todos los puntos corresponden a la **carga que maximiza la potencia** del cierre respectivo. Las guías del **1 %, 5 % y 10 %** son valores ilustrativos para cuantificar la sensibilidad. Garrett y Cummins (2007) formulan el criterio como una desigualdad de orden de magnitud en su ecuación (2.33).

![Límites del Froude de referencia para tres guías de descenso](../resultados/etapa-4/limites-de-descenso.svg)

## Dependencia con la velocidad y la profundidad

Sean $\delta=(z_0-z_4)/h$ el descenso relativo, $\epsilon=A/A_c$ el bloqueo y $U$ la velocidad impuesta en cada cierre. Por Bernoulli entre la entrada y el bypass,

$$
\delta=K(\epsilon)\frac{U^2}{gh},\qquad
K_{\rm entrada}=\frac12\left[\left(\frac{u_{4*}}{U}\right)^2-1\right],
\qquad
K_{\rm salida}=\frac12\left[1-\left(\frac{u_{0*}}{U}\right)^2\right].
$$

En el caso de entrada fija, $U=u_0$. El cociente $u_{4*}/U$ se obtiene de (2.29) y da $K_{\rm entrada}=4\epsilon(3-\epsilon)/[9(1-\epsilon)^2]$. En control por salida, $U=u_4=\sqrt{2g\zeta_0}$, y $u_{0*}/U$ se calcula en la carga óptima mediante el cierre de la §2.2. Por eso $U/\sqrt{gh}$ es el Froude aguas arriba en el primer caso y el Froude de referencia del bypass en el segundo.

A bloqueo fijo, duplicar $U$ cuadruplica el descenso relativo y duplicar $h$ lo reduce a la mitad. En el cierre por salida, duplicar el desnivel $\zeta_0$ duplica el descenso relativo. Al acercarse a un bloqueo unitario, $K_{\rm entrada}$ diverge mientras que $K_{\rm salida}\to1/3$, ya que $u_{0*}/u_4\to1/\sqrt3$.

## Cómo usar las curvas

Para una guía elegida $\tau$ y un bloqueo dado, resolver la igualdad $\delta=\tau$ da

$$
\mathrm{Fr}_{\mathrm{ref},\lim}=\sqrt{\frac{\tau}{K}},\qquad
U_{\lim}=\sqrt{\frac{\tau gh}{K}},\qquad
h_{\min}=\frac{KU^2}{g\tau}.
$$

Cada expresión describe el mismo cruce. A profundidad fija, los valores de $U$ inferiores a $U_{\lim}$ cumplen la guía de descenso. A velocidad fija, las profundidades mayores que $h_{\min}$ la cumplen. Cumplir la guía solo comprueba el cambio de sección por descenso de superficie. En particular, los valores altos de Froude que se ven a bloqueo pequeño requieren evaluar las demás hipótesis del canal y del cierre.

**Ejemplo con guía del 5 %**, usando $g=9{,}81\ \mathrm{m/s^2}$.

| Bloqueo | $U_{\lim}$ entrada, $h=20$ m | $U_{\lim}$ salida, $h=20$ m | $h_{\min}$ entrada, $U=2$ m/s | $h_{\min}$ salida, $U=2$ m/s |
|---:|---:|---:|---:|---:|
| 20 % | 5,02 m/s | 8,74 m/s | 3,17 m | 1,05 m |
| 50 % | 2,10 m/s | 6,53 m/s | 18,12 m | 1,87 m |
| 80 % | 0,71 m/s | 5,74 m/s | 159,47 m | 2,43 m |

Las profundidades se obtienen al invertir el criterio del modelo. Por ejemplo, el resultado de 159,47 m a 80 % de bloqueo cuantifica cuán restrictivo resulta imponer $u_0=2\ \mathrm{m/s}$ en ese caso.

## Bloqueo límite para entrada fija

$$
b_\tau=\sqrt{1+\frac{2\tau gh}{U^2}},\qquad
\epsilon_{\lim}=\frac{3(b_\tau-1)}{3b_\tau+1}.
$$

Primero se despeja $b_\tau=u_{4*}/u_0$ de la igualdad $\delta=\tau$. Después se invierte $b_\tau=(3+\epsilon)/(3(1-\epsilon))$. Siguiendo la rama de entrada fija, todo bloqueo inferior a $\epsilon_{\lim}$ queda por debajo de la guía.

| Profundidad | $U=1$ m/s | $U=2$ m/s | $U=3$ m/s |
|---:|---:|---:|---:|
| 10 m | 63,18 % | 39,16 % | 25,05 % |
| 20 m | 72,65 % | 51,75 % | 37,01 % |
| 40 m | 80,03 % | 63,18 % | 49,66 % |

La tabla utiliza $\tau=0{,}05$. A $2\ \mathrm{m/s}$, duplicar el tirante de 20 a 40 m desplaza el cruce de 51,75 % a 63,18 % de bloqueo. El valor de 51,75 % reproduce el cruce señalado en la etapa 3.

## Reproducción y comprobaciones

~~~sh
python3 -m pip install matplotlib==3.10.8
python3 etapa4.py
python3 -m unittest -v
~~~

El [CSV](../resultados/etapa-4/sensibilidad.csv) contiene 199 bloqueos de 0,005 a 0,995. Las columnas `K_entrada` y `K_salida` permiten reevaluar el descenso para otros valores de $U$, $h$ y $g$. Las demás columnas registran el Froude límite, la velocidad límite con $h=20\ \mathrm m$ y el tirante mínimo con $U=2\ \mathrm{m/s}$ para cada guía. El gráfico usa los mismos datos del CSV.

Se contrastó el factor de entrada con (2.33). Se evaluaron de nuevo **1194 cruces** con el modelo de la etapa 2 a una profundidad de 37 m y una densidad diferente de la usada para obtener las curvas. En cada caso se recuperó el descenso objetivo. También se comprobaron las nueve combinaciones de la tabla de bloqueo límite.

Garrett, C. y Cummins, P. (2007). *The efficiency of a turbine in a tidal channel*. Journal of Fluid Mechanics, 588, 243–251. Ecuaciones (2.29), (2.33) y §2.2. [DOI 10.1017/S0022112007007781](https://doi.org/10.1017/S0022112007007781).
