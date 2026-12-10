# Etapa 1 · Reconstrucción físico-matemática del modelo de Garrett y Cummins (2007)

**Proyecto** · Modelamiento físico-matemático e implementación computacional del efecto de bloqueo en turbinas mareomotrices mediante el modelo de Garrett y Cummins (2007).

El informe reconstruye la sección 2 y la figura 1 del artículo adjunto, incluidas la optimización local de la §2.1 y la condición alternativa de salida de la §2.2. Se conserva la notación física de los autores. Los números (2.1)–(2.37) remiten al artículo, con la densidad restaurada para trabajar en SI. Los rótulos R1 y siguientes identifican pasos intermedios, demostraciones y comprobaciones de este informe. La ecuación (2.31) requiere una corrección de signo explícita (§8). El análisis del recurso de todo un canal y el dimensionamiento de varias filas, tratados por los autores con apoyo en un modelo anterior, quedan fuera del modelo local aquí reconstruido.

## 1. Descripción física

Una corriente mareal atraviesa un canal de sección transversal uniforme $A_c$. Una turbina ocupa un área frontal $A$ en una sección interior del canal. El disco actuador ideal representa el rotor mediante una fuerza axial distribuida y un salto de presión. El fluido cruza ambas caras del disco con la misma velocidad $u_1$. El artículo permite interpretar $A$ como la suma de las áreas de varias turbinas de una fila si la velocidad que atraviesa cada una es la misma.

~~~mermaid
flowchart LR
    U["0 · Aguas arriba · u₀, p₀"]
    D["1 y 2 · Disco · u₁, p₁ y p₂"]
    W["3 · Estela · u₃, p₄"]
    B["4 · Bypass · u₄, p₄"]
    M["5 · Flujo mezclado · u₀, p₅"]
    U --> D --> W --> M
    U --> B --> M
~~~

Esquema propio basado en la figura 1, p. 245. Las regiones 3 y 4 pertenecen al **mismo corte transversal**, antes de la mezcla lateral. Las ramas que llegan a 5 representan el escenario con mezcla.

| Región | Área ocupada | Velocidad axial | Presión modificada |
|---|---:|---:|---:|
| 0 · Entrada no perturbada | $A_c$, de la que $A_0$ alimenta el disco | $u_0$ | $p_0$ |
| 1 · Cara anterior del disco | $A$ | $u_1$ | $p_1$ |
| 2 · Cara posterior del disco | $A$ | $u_1$ | $p_2$ |
| 3 · Núcleo de estela establecido | $A_3$ | $u_3$ | $p_4$ |
| 4 · Bypass junto a la estela | $A_4=A_c-A_3$ | $u_4$ | $p_4$ |
| 5 · Corte posterior a la mezcla | $A_c$ | $u_0$ | $p_5$ |

La corriente se divide entre el tubo que alimenta el disco y el bypass. En la rama con extracción, el núcleo pierde velocidad, por lo que el tubo pasa de $A_0$ a $A$ y después a $A_3$. El bypass se acelera en el espacio restante. En la zona posterior la diferencia de velocidades puede desaparecer por mezcla lateral. Los balances 0 → 3/4 y 3/4 → 5 usan dos volúmenes de control distintos.

## 2. Hipótesis y simplificaciones

| Hipótesis y respaldo | Intervención matemática | Fenómeno omitido y limitación |
|---|---|---|
| **Flujo estacionario en el problema local**, explícito en §2. | Los balances no tienen términos de acumulación. Se fija una condición instantánea de flujo para optimizar. | Transitorios del rotor y del flujo, inversión de la marea y desfases. El resultado local no entrega por sí solo producción promediada sobre un ciclo. |
| **Densidad constante e incompresibilidad efectiva**, implícitas en continuidad volumétrica y en el uso de un único $\rho$ en §2. | La densidad se cancela en (2.1)–(2.3) y es un factor común del flujo de momento y de energía. El artículo toma $\rho=1$ en el álgebra. | Compresibilidad y estratificación dinámica. Se modela un fluido homogéneo. |
| **Perfiles uniformes en los cortes representativos**, explícitos en §2. | $u_0,p_0$ son uniformes aguas arriba. $u_1,p_1,p_2$ son uniformes sobre sus respectivas caras. En 3/4 se usan dos velocidades uniformes por regiones y una presión común. En 5 se impone recuperación de $u_0$. | Cizalla vertical, capas límite y perfiles de velocidad dentro de la propia estela. Los flujos integrados se calculan sin coeficientes de corrección de perfil. |
| **Presión modificada y caída localizada en el disco**, explícitas en §2. | $p=p_{\rm físico}+\rho gz$. Fuera del disco se usa Bernoulli por trayectorias. Las ramas comparten $p_4$, y el salto $p_1-p_2$ determina la fuerza. | Variaciones transversales no hidrostáticas en los cortes de evaluación y pérdidas distribuidas en las trayectorias donde se aplica Bernoulli. La presión común en 3/4 no obliga a que las velocidades sean iguales. |
| **Rotación de la estela despreciada**, explícita en §2. | Solo entra la componente axial en los balances. | Momento angular y energía cinética tangencial de un rotor real. El modelo no predice torque, velocidad angular ni cargas de pala. |
| **Disco ideal y potencia sin pérdidas internas**, explícito en la formulación de §2. | $F=A(p_1-p_2)$ y $P=Fu_1$. | Geometría de pala, pérdidas mecánicas y eléctricas, y estructuras de soporte ausentes de este volumen de control. La potencia calculada es mecánica ideal. |
| **Canal de sección uniforme y aproximadamente constante**, explícito al inicio de §2 y comprobado en §2.1. | Se usa el mismo $A_c$ en los cortes. El balance local no introduce fuerza axial de pared, fricción de fondo ni presión sobre paredes inclinadas. Estas omisiones se deducen de (2.4) y (2.15). | Batimetría variable, arrastre de paredes y cambios apreciables de tirante. La comprobación de superficie libre se expone en §7. El artículo no exige una forma rectangular específica. |
| **Estela y bypass distinguibles hasta el corte 3/4**, explícito en §2. | El tubo central conserva su caudal hasta 3. La mezcla se trata aguas abajo en un balance separado si existe el corte 5. | Difusión y entrainment progresivos dentro del tramo de balance inicial. El modelo no predice longitud de estela ni tasa de mezcla. |
| **Control por separación en la salida**, hipótesis adicional solo en §2.2. | El canal corto conecta dos cuencas grandes cuyo desnivel fija $u_4$. La separación a la salida domina sobre aceleración local y fricción del canal. | Retroacción de las turbinas sobre la marea de las cuencas y regímenes mixtos de control. En este caso no se requiere restablecer un corte uniforme 5 dentro del canal. |

## 3. Variables y parámetros

| Símbolo | Nombre | Significado físico | Unidad SI | Papel |
|---|---|---|---|---|
| $\rho$ | Densidad | Densidad del agua, uniforme | $\mathrm{kg\,m^{-3}}$ | Parámetro |
| $g$ | Gravedad | Aceleración de la gravedad | $\mathrm{m\,s^{-2}}$ | Parámetro |
| $h$ | Profundidad | Tirante de referencia para el criterio de área constante | $\mathrm{m}$ | Entrada geométrica para validez |
| $z$ | Cota | Coordenada vertical positiva hacia arriba | $\mathrm{m}$ | Coordenada |
| $\zeta_0$ | Desnivel entre cuencas | Diferencia positiva de elevación en el sentido del flujo | $\mathrm{m}$ | Entrada en §2.2 |
| $A_c,A$ | Áreas de canal y rotor | Sección completa y área frontal del disco | $\mathrm{m^2}$ | Entradas geométricas |
| $A_0,A_3,A_4$ | Áreas de flujo | Tubo central inicial, estela establecida y bypass en el corte 3/4 | $\mathrm{m^2}$ | Calculadas |
| $u_0,u_1,u_3,u_4$ | Velocidades axiales | Entrada, disco, estela y bypass | $\mathrm{m\,s^{-1}}$ | $u_0$ fijo en §2.1 o calculado en §2.2. $u_3$ recorre la curva de carga. $u_1$ se calcula. $u_4$ se calcula en §2.1 o se fija en §2.2 |
| $Q,Q_T$ | Caudales | Caudal total y caudal a través del disco | $\mathrm{m^3\,s^{-1}}$ | Calculados |
| $p_0,p_1,p_2,p_4,p_5$ | Presiones modificadas | Valores en los cortes de la figura 1 | $\mathrm{Pa}$ | Se calculan diferencias. Se elige una referencia para valores absolutos modificados |
| $F$ | Empuje axial | Magnitud de la fuerza del agua sobre el disco, positiva aguas abajo | $\mathrm{N}$ | Calculada |
| $P,P_{\rm ref}$ | Potencias | Potencia mecánica del disco y potencia de referencia de la cerca completa | $\mathrm{W}$ | Calculadas |
| $\epsilon,r,\alpha,b$ | Bloqueo y cocientes de velocidad | $A/A_c,u_3/u_0,u_1/u_0,u_4/u_0$ | $1$ | $\epsilon,r$ son entradas locales. $\alpha,b$ se calculan |
| $C_P,C_D,C_T,\beta$ | Coeficientes | Potencia respecto de $u_0$, arrastre de los autores, empuje con presión dinámica y potencia máxima respecto de $u_4$ | $1$ | Calculados |
| $\mathrm{Fr}_0$ | Froude aguas arriba | $u_0/\sqrt{gh}$ | $1$ | Diagnóstico de validez |

Los símbolos auxiliares $\alpha,b,y,s,w,x,\theta,C_P,C_T$ de este informe se declaran donde se usan. El artículo emplea explícitamente $\epsilon,r,C_D,\beta$ y las normalizaciones por $u_0$ y $u_4$.

## 4. Desarrollo matemático

### Continuidad

$$
Q_T=A_0u_0=Au_1=A_3u_3. \qquad (2.1)
$$

La pared lateral del tubo de corriente es impermeable al flujo medio. Su caudal es común a los cortes 0, disco y 3.

$$
Q=A_cu_0=(A_c-A_3)u_4+A_3u_3,\qquad
A_c(u_4-u_0)=A_3(u_4-u_3). \qquad (2.2)\text{–}(2.3)
$$

El caudal total aguas abajo es la suma de las dos ramas, y la segunda igualdad resulta de reagrupar sus términos.

### Momento y Bernoulli

$$
(p_0-p_4)A_c-F
=\rho\left[(A_c-A_3)u_4^2+A_3u_3^2-A_cu_0^2\right]. \qquad (2.4)
$$

El miembro izquierdo es la fuerza axial neta sobre el agua. La reacción del disco es $-F$. El derecho es el flujo saliente de momento menos el entrante.

$$
p_0+\tfrac12\rho u_0^2=p_4+\tfrac12\rho u_4^2
\quad\Longrightarrow\quad
p_0-p_4=\tfrac12\rho(u_4^2-u_0^2). \qquad (2.5)
$$

La trayectoria de bypass evita el disco y el balance termina antes de la mezcla. La presión modificada ya incorpora energía potencial gravitatoria por unidad de volumen.

$$
\begin{aligned}
F/\rho
&=A_c(u_0^2-u_4^2)+A_3(u_4^2-u_3^2)+\tfrac12 A_c(u_4^2-u_0^2)\\
&=A_3(u_4-u_3)\left[u_4+u_3-\tfrac12(u_4+u_0)\right].
\end{aligned}
$$

La segunda línea usa $A_c(u_4-u_0)=A_3(u_4-u_3)$ para eliminar $A_c$ del término de diferencia de cuadrados.

$$
F=\tfrac12\rho A_3(u_4-u_3)(u_4+2u_3-u_0). \qquad (2.6)
$$

Esta es la fuerza deducida del volumen de control completo entre 0 y 3/4.

$$
p_0+\tfrac12\rho u_0^2=p_1+\tfrac12\rho u_1^2,\qquad
p_2+\tfrac12\rho u_1^2=p_4+\tfrac12\rho u_3^2. \qquad (\mathrm{R1})
$$

Los dos tramos de Bernoulli por el tubo central se detienen en caras opuestas del disco. Atravesar el disco con una sola constante de Bernoulli eliminaría la extracción de energía.

$$
p_1-p_2=(p_0-p_4)+\tfrac12\rho(u_0^2-u_3^2)
=\tfrac12\rho(u_4^2-u_3^2),\qquad
F=A(p_1-p_2)=\tfrac12\rho A(u_4^2-u_3^2). \qquad (2.7)\text{–}(2.8)
$$

La última igualdad del salto usa (2.5). La presión modificada y la presión física tienen el mismo salto entre caras a la misma cota.

$$
A_3(u_4+2u_3-u_0)=A(u_4+u_3)
\quad\Longrightarrow\quad
u_1=\frac{u_3(u_4+u_3)}{u_4+2u_3-u_0}. \qquad (2.9)
$$

Se igualan (2.6) y (2.8), se cancela $u_4-u_3>0$ en la rama activa y se usa $A_3/A=u_1/u_3$. Los extremos degenerados se interpretan por continuidad.

### Bloqueo y solución de la velocidad de bypass

$$
\epsilon=\frac{A}{A_c},\qquad
u_3(u_4-u_0)=\epsilon u_1(u_4-u_3). \qquad (2.21)
$$

El bloqueo mide el área del disco respecto del canal. La segunda igualdad elimina $A_3$ entre (2.1) y (2.3).

$$
\begin{aligned}
(u_4-u_0)(u_4+2u_3-u_0)&=\epsilon(u_4^2-u_3^2),\\
(1-\epsilon)u_4^2-2(u_0-u_3)u_4+u_0^2-2u_0u_3+\epsilon u_3^2&=0 .
\end{aligned}
\qquad (2.22)
$$

La primera línea surge al insertar (2.9) en (2.21), cancelar $u_3$ en el interior y multiplicar por el denominador. La segunda es la expansión de la misma igualdad.

$$
u_4=\frac{u_0-u_3+\sqrt{\epsilon(u_0-u_3)^2+(1-\epsilon)^2u_3^2}}{1-\epsilon}. \qquad (2.23)
$$

Al aplicar la fórmula cuadrática, el radicando original $\epsilon u_0^2-2\epsilon u_0u_3+(1-\epsilon+\epsilon^2)u_3^2$ se escribe como suma de cuadrados. Para $0<\epsilon<1$ y $0<u_3<u_0$, el polinomio de (2.22) evaluado en $u_4=u_0$ vale $-\epsilon(u_0^2-u_3^2)<0$. La raíz mayor es la única superior a $u_0$, tal como exige (2.3) para una estela de área positiva.

### Potencia y verificación por energía

$$
P=(p_1-p_2)Q_T=Fu_1
=\frac{\rho A}{2}\frac{u_3(u_4+u_3)(u_4^2-u_3^2)}{u_4+2u_3-u_0}. \qquad (2.10)
$$

El disco ideal convierte en potencia mecánica la caída de presión multiplicada por el caudal que lo atraviesa.

$$
P=A_cu_0(p_0+\tfrac12\rho u_0^2)
-(A_c-A_3)u_4(p_4+\tfrac12\rho u_4^2)
-A_3u_3(p_4+\tfrac12\rho u_3^2). \qquad (2.11)
$$

El balance de energía da la diferencia de flujos de energía mecánica de 0 y 3/4. Por (2.5) los factores de energía por volumen en 0 y bypass son idénticos. Por continuidad, la diferencia de los caudales asociados a esos dos términos es $A_3u_3$. Queda $A_3u_3\,\rho(u_4^2-u_3^2)/2$, igual a (2.10) por (2.1).

### Mezcla posterior y potencia de referencia

$$
(A_c-A_3)(p_4+\rho u_4^2)+A_3(p_4+\rho u_3^2)
=A_c(p_5+\rho u_0^2). \qquad (2.15)
$$

Este balance de momento abarca 3/4 → 5. No hay disco en ese intervalo y la velocidad uniforme final vuelve a $u_0$ por continuidad.

$$
p_5-p_4=\rho\left[u_4^2-u_0^2-\frac{A_3}{A_c}(u_4^2-u_3^2)\right]
=\rho(u_4-u_0)(u_0-u_3). \qquad (2.20)
$$

Se despeja $p_5-p_4$ y se sustituye (2.3). La presión modificada se recupera parcialmente cuando se mezclan las corrientes.

$$
p_0-p_5=\tfrac12\rho(u_4-u_0)(u_4+2u_3-u_0). \qquad (2.16)
$$

La expresión resulta de restar (2.20) de (2.5).

$$
P_{\rm ref}=Q(p_0-p_5)
=\tfrac12\rho A_cu_0(u_4-u_0)(u_4+2u_3-u_0)=Fu_0,\qquad
\frac{P}{P_{\rm ref}}=\frac{u_1}{u_0}\quad(F>0).
\qquad (2.14),(2.17)\text{–}(2.19)
$$

$P_{\rm ref}$ compara con una cerca completa que aprovecha la misma caída neta y el mismo caudal. La igualdad con $Fu_0$ se obtiene sustituyendo (2.3) en (2.6). El balance 0 → 5 tiene velocidades uniformes iguales, así que el flujo cinético neto se cancela. El resto de la potencia se disipa en la mezcla y vale $P_{\rm ref}-P=F(u_0-u_1)$.

## 5. Adimensionalización

$$
r=\frac{u_3}{u_0},\qquad \alpha=\frac{u_1}{u_0},\qquad b=\frac{u_4}{u_0},\qquad
C_P=\frac{P}{\tfrac12\rho A u_0^3},\qquad
C_D=\frac{F}{\rho A u_0^2},\qquad C_T=\frac{F}{\tfrac12\rho A u_0^2}=2C_D .
\qquad (\mathrm{R2})
$$

$r$ mide la velocidad residual de estela. $\alpha$ mide el caudal por el disco relativo a $Au_0$. $b$ mide la aceleración del bypass. $C_P$ se normaliza con el flujo cinético de referencia a través del área del rotor. El $C_D$ del artículo carece del factor $1/2$ de la convención de $C_T$ aquí indicada.

$$
b=\frac{1-r+\sqrt{\epsilon(1-r)^2+(1-\epsilon)^2r^2}}{1-\epsilon},\qquad
\alpha=\frac{r(b+r)}{b+2r-1},\qquad C_T=b^2-r^2,\qquad C_P=\alpha C_T .
\qquad (\mathrm{R3})
$$

Estas relaciones se obtienen dividiendo (2.23), (2.9), (2.8) y (2.10) por sus escalas. La curva local depende solo de bloqueo y carga. Al redimensionar, $F$ escala como $\rho A u_0^2$ y $P$ como $\rho A u_0^3$.

$$
\theta=\frac{A_3}{A_c}=\frac{b-1}{b-r}=\frac{\epsilon\alpha}{r},
\qquad 1-\theta=\frac{1-r}{b-r},\qquad \frac{A_0}{A}=\alpha .
\qquad (\mathrm{R4})
$$

Las fracciones de área se deducen de (2.1)–(2.3). La primera forma para $\theta$ permite evaluar su límite cuando $r$ tiende a cero con bloqueo positivo. Los casos con $b=r$ se resuelven por continuidad física.

## 6. Optimización

### 6.1 Velocidad de entrada fija · §2.1 del artículo

Con $\epsilon,u_0,A,\rho$ fijos, se maximiza $C_P$ respecto de $r$, o equivalentemente $P$ respecto de $u_3$. Los autores primero ubican numéricamente el máximo y luego comprueban la estacionariedad por derivación implícita de (2.22). La reconstrucción siguiente conserva ese problema y demuestra además la unicidad global.

$$
(b+r-1)^2=\epsilon b^2+(1-\epsilon)r^2,\qquad
y=\frac{r}{b},\quad s=\sqrt{\epsilon+(1-\epsilon)y^2},\quad
w=s-y,\quad x=1-w=\frac1b . \qquad (\mathrm{R5})
$$

El cuadrado se obtiene completando (2.22) en variables normalizadas. Se toma la raíz positiva porque $b+r-1>0$ en la rama física. Esta sustitución algebraica también permite analizar el control por salida.

$$
w(w+2y)=\epsilon(1-y^2),\qquad
w'=-\frac{w+\epsilon y}{w+y},\qquad
r=\frac{y}{1-w},\qquad
\frac{dr}{dy}=\frac{s-\epsilon}{s(1-w)^2}>0 . \qquad (\mathrm{R6})
$$

La primera identidad sigue de $s=w+y$. Al derivarla se obtiene $w'$. Para $0<\epsilon<1$, $s\ge\sqrt{\epsilon}>\epsilon$, de modo que maximizar respecto de $y$ conserva el orden respecto de $r$. Ambos recorren de 0 a 1.

$$
\frac{u_1}{u_4}=\frac{y(1+y)}{s+y},\qquad
C_P=\frac{y(1+y)w}{\epsilon(1-w)^3}\quad(0<\epsilon<1). \qquad (\mathrm{R7})
$$

La primera igualdad reescala (2.9) por $u_4$. Para la segunda, $C_P=(u_1/u_4)(1-y^2)b^3$ y $(1-y^2)/(s+y)=w/\epsilon$.

$$
\begin{aligned}
\frac{d\log C_P}{dy}
&=\frac{1+2y}{y(1+y)}+\frac{(1+2w)w'}{w(1-w)}\\[2pt]
&=\frac{(1+2y)(1-w)s(1-y)-y(1+2w)(1+y^2+yw)}
 {y(1-y^2)(1-w)s}\\[2pt]
&=\frac{(1-w-3y)\big[(1+y)w+y^2\big]}
 {y(1-y^2)(1-w)s}.
\end{aligned}
\qquad (\mathrm{R8})
$$

Para la segunda línea se sustituye $w'$ y se usa $(w+\epsilon y)/w=(1+y^2+yw)/(1-y^2)$. La última línea resulta al desarrollar y factorizar el numerador. El denominador y el factor entre corchetes son positivos en el interior. Como $1-w-3y=(1-w)(1-3r)$, la potencia crece para $r<1/3$ y decrece para $r>1/3$. En ambos extremos se anula para $\epsilon>0$. Así, $r_*=1/3$ es el único máximo global.

$$
C_P\big|_{\epsilon\to0}=\tfrac12(1+r)(1-r^2),\qquad
\frac{d C_P}{dr}\bigg|_{\epsilon\to0}=\tfrac12(1+r)(1-3r). \qquad (2.13),(\mathrm{R9})
$$

En el límite no confinado $b\to1$ y $\alpha\to(1+r)/2$, con lo que se recupera Lanchester–Betz y el mismo máximo. Al derivar este caso directamente se evita dividir por $\epsilon$.

$$
u_{3*}=\frac{u_0}{3},\qquad
u_{4*}=u_0\frac{3+\epsilon}{3(1-\epsilon)},\qquad
u_{1*}=u_0\frac{2}{3(1+\epsilon)} .
\qquad (2.29)
$$

Al sustituir $r_*$ en (R3), la raíz vale $(1+\epsilon)/3$. El confinamiento acelera el bypass óptimo y reduce la velocidad a través del rotor para el mismo $u_0$.

$$
F_*=\frac{4}{9}\rho A u_0^2\frac{1+\epsilon}{(1-\epsilon)^2},\qquad
P_{\max}=\frac{16}{27(1-\epsilon)^2}\,\frac{\rho A u_0^3}{2},\qquad
\frac{P_{\max}}{P_{{\rm ref},*}}=\frac{2}{3(1+\epsilon)} .
\qquad (2.32),(2.27),(2.30)
$$

Se obtiene $F_*$ evaluando (2.8) y luego $P_{\max}$ multiplicando por $u_{1*}$. La fracción aprovechada del presupuesto de energía a la misma carga cae de $2/3$ a $1/3$ conforme aumenta el bloqueo. $C_{P,\max}>1$ para $\epsilon>1-\sqrt{16/27}\simeq0.2302$ porque el denominador es el flujo cinético de referencia sobre $A$, mientras que el modelo recoge trabajo de presión en el canal.

### 6.2 Velocidad de bypass fija · §2.2 del artículo

$$
u_4=\sqrt{2g\zeta_0},\qquad
\frac{u_0}{u_4}=1+y-s,\qquad
C_{P,4}(y)=\frac{P}{\tfrac12\rho A u_4^3}
=\frac{y(1-y)(1+y)^2}{s+y}. \qquad (\mathrm{R10})
$$

El desnivel entre cuencas fija $u_4$ por Bernoulli en el bypass y la separación de salida controla la corriente. Se varía $y=u_3/u_4$ mientras $u_0$ responde según (2.22), aquí resuelta mediante (R5). El artículo presenta los valores intermedios en su figura 2.

$$
\frac{d\log C_{P,4}}{dy}
=\frac{(1+y-3y^2)s-y}{y(1-y^2)s},\qquad
1+y_*-3y_*^2-\frac{y_*}{\sqrt{\epsilon+(1-\epsilon)y_*^2}}=0 . \qquad (\mathrm{R11})
$$

Este cierre escalar es una derivación del informe a partir del mismo modelo. Para obtenerlo se escribe $C_{P,4}=y(1+y)w/\epsilon$, se deriva y se sustituye (R6). En $0<y\le1/6$ el miembro izquierdo de la condición es positivo porque $1+y-3y^2\ge1$ y $y/s<1$ para $\epsilon>0$. Para $y\ge1/6$ su derivada $1-6y-\epsilon/s^3$ es negativa y en $y=1$ el miembro vale $-2$. La potencia se anula en los dos extremos y el cambio único de signo identifica el máximo global sin elevar al cuadrado la ecuación.

$$
\begin{aligned}
u_{3*}&=y_*u_4,& u_{0*}&=(1+y_*-s_*)u_4,&
u_{1*}&=\frac{y_*(1+y_*)}{s_*+y_*}\,u_4,\\
F_*&=\tfrac12\rho A u_4^2(1-y_*^2),&
P_{\max}&=\beta\,\tfrac12\rho A u_4^3,&
\beta&=C_{P,4}(y_*).
\end{aligned}
\qquad (2.37),(\mathrm{R12})
$$

Se evalúan las velocidades y el empuje sobre la raíz para cada bloqueo. El óptimo de §2.1 corresponde a otra restricción, por lo que no se puede imponer en este cálculo.

| $\epsilon$ | $u_{0*}/u_4$ | $u_{1*}/u_4$ | $u_{3*}/u_4$ | $\beta$ |
|---:|---:|---:|---:|---:|
| $0$ (límite) | 1,0000 | 0,6667 | 0,3333 | 0,5926 |
| 0,20 | 0,8621 | 0,6503 | 0,4853 | 0,4971 |
| 0,50 | 0,7350 | 0,6170 | 0,5379 | 0,4385 |
| 0,80 | 0,6354 | 0,5915 | 0,5648 | 0,4028 |
| $1$ (límite) | 0,5774 | 0,5774 | 0,5774 | 0,3849 |

Cuando $\epsilon\to0$, $s\to y$, $C_{P,4}\to(1+y)(1-y^2)/2$ y se obtiene (2.34). Cuando $\epsilon\to1^-$, $s\to1$, $u_0,u_1,u_3\to yu_4$ y $C_{P,4}\to y(1-y^2)$. Derivando este último polinomio se obtiene $y_*=1/\sqrt3$ y $\beta=2/(3\sqrt3)$, como en (2.35)–(2.36).

## 7. Condición de validez de la sección constante

$$
z_0-z_4=\frac{p_0-p_4}{\rho g}=\frac{u_4^2-u_0^2}{2g},\qquad
\frac{z_0-z_4}{h}=\tfrac12(b^2-1)\,\mathrm{Fr}_0^2,\qquad
\mathrm{Fr}_0=\frac{u_0}{\sqrt{gh}} . \qquad (\mathrm{R13})
$$

En la superficie libre expuesta a una misma presión atmosférica, la diferencia de presión modificada es $\rho g$ por la diferencia de cota. Bernoulli da un descenso aguas abajo hacia 3/4. El último cociente sirve para cualquier carga de la rama local cuando se comprueba la validez de la hipótesis.

$$
\frac{z_0-z_{4*}}{h}
=\frac{4\epsilon(3-\epsilon)}{9(1-\epsilon)^2}\,\mathrm{Fr}_0^2 \ll 1
\quad\Longleftrightarrow\quad
\frac{u_0^2}{gh}\ll\frac{9(1-\epsilon)^2}{4\epsilon(3-\epsilon)}
\qquad (0<\epsilon<1). \qquad (2.33)
$$

Esta es la condición del artículo al sustituir $b_*$ de (2.29). Al aumentar $h$ o $g$ disminuye el descenso relativo. Al aumentar $u_0$ o el bloqueo crece el descenso, con una amplificación proporcional a $(1-\epsilon)^{-2}$ cerca de una cerca completa. Para bloqueo pequeño cae la perturbación inducida por el disco y se mantiene la premisa general de un régimen de bajo Froude para el canal abierto. Si el descenso deja de ser pequeño frente a $h$, o si la geometría convierte desplazamientos pequeños en cambios importantes de área, mantener el mismo $A_c$ pierde justificación. El artículo usa $\ll$, sin prescribir una tolerancia numérica ni un umbral de transición de régimen.

## 8. Auditoría matemática

### Dimensiones

| Ecuaciones | Cadena dimensional en SI |
|---|---|
| (2.1)–(2.3), (2.21), (R4) | $[Au]=\mathrm{m^3\,s^{-1}}$. En (2.21) queda $[u^2]=\mathrm{m^2\,s^{-2}}$ porque $\epsilon$ es un cociente de áreas. En (R4) todas las fracciones son adimensionales. |
| (2.4), (2.6), (2.8), (2.15), (2.32), (R12) | $[\rho Au^2]=[pA]=\mathrm{kg\,m\,s^{-2}}$. Cada término de flujo de momento o presión representa una fuerza. |
| (2.5), (2.7), (2.16), (2.20), (2.31), (R1) | $[p]=[\rho u^2]=[\rho gz]=\mathrm{kg\,m^{-1}\,s^{-2}}$. |
| (2.9), (2.12), (2.22), (2.23), (2.25), (2.29), (R10), (R12) | Los cocientes de velocidades dimensionales son de tipo $u^2/u$, las cuadráticas contienen solo términos de tipo $u^2$ y el radicando de (2.23) tiene esa misma unidad. $[g\zeta_0]=[u^2]$. |
| (2.10), (2.11), (2.13), (2.14), (2.17), (2.18), (2.26), (2.27), (2.34)–(2.37), (R12) | $[Fu]=[pQ]=[\rho Au^3]=\mathrm{kg\,m^2\,s^{-3}}$. Todas las potencias corresponden a vatios con $\rho$ restituida. |
| (2.19), (2.24), (2.28), (2.30), (R2)–(R12) | Cocientes de velocidades, áreas y potencias, coeficientes y derivadas respecto de variables adimensionales tienen dimensión uno. |
| (2.33), (R13) | $[p/(\rho g)]=\mathrm m$ y $[u_0^2/(gh)]=1$. |

### Límites y comprobaciones de consistencia

- **Rama activa.** Para $0<\epsilon<1$ y $0<r<1$, se obtiene $u_4>u_0$, $0<A_3<A_c$, $F>0$ y $P>0$. De (2.9), $u_1/u_3>1$ porque $u_0>u_3$. Para ver que $u_1<u_0$, la diferencia entre el denominador y el numerador de $\alpha=y(1+y)/[(1-w)(s+y)]$ es $s(1-s)>0$. Por tanto $u_3<u_1<u_0<u_4$. El área del tubo se expande entre 0, disco y estela, y $P_{\rm ref}-P>0$ cuando hay mezcla.
- **Rotor descargado.** Al tomar $r\to1^-$ con $\epsilon<1$, $b,\alpha\to1$, $F,P,P_{\rm ref}\to0$ y todas las diferencias de presión se anulan. La razón $P/P_{\rm ref}$ tiende a uno, aunque en el extremo exacto es indeterminada como cociente $0/0$.
- **Estela estancada como límite.** Para $r\to0^+$ con $0<\epsilon<1$, $b\to1/(1-\sqrt{\epsilon})$, $A_3/A_c\to\sqrt{\epsilon}$ y $u_1,P\to0$. Permanece una fuerza de bloqueo finita a $\epsilon$ fijo. El extremo se evalúa por límite porque el caudal del tubo se anula. Para $\epsilon\to0$ a $r>0$ se recupera la rama no confinada. Los límites $r\to0$ y $\epsilon\to0$ no son intercambiables.
- **Bloqueo despreciable.** A $r>0$ fijo, $\epsilon\to0$ da $b\to1$, $\alpha\to(1+r)/2$ y (2.12)–(2.13). En el óptimo se recuperan $C_P=16/27$ y $C_D=4/9$. Este es el límite de los coeficientes con $A>0$, por ejemplo al aumentar $A_c$.
- **Bloqueo próximo a uno con $u_0$ fijo.** Para $0<r<1$ fijo, $(1-\epsilon)u_4\to2(u_0-u_3)$ y $u_1\to u_3$. El término dominante de $P$ es $2\rho A u_3(u_0-u_3)^2/(1-\epsilon)^2$, como en (2.25)–(2.26), y $P/P_{\rm ref}\to r$, como en (2.28). La divergencia formal muestra que mantener una entrada impuesta requiere un salto de presión creciente. El caso de cerca completa exige otro cierre y la condición (2.33) ya falla al acercarse lo suficiente a uno con $\mathrm{Fr}_0>0$ fijo.
- **Control por salida.** Con $u_4$ fijo, la potencia normalizada queda finita en los dos límites de bloqueo. Los valores $16/27$ y $2/(3\sqrt3)$ reproducen (2.34) y (2.36).
- **Comprobaciones aritméticas.** Se contrastaron continuidad, momento, energía, recuperación de presión, cambios de variable, factorización de derivadas y valores óptimos. Se evaluaron 747 igualdades en una malla de nueve bloqueos entre 0 y 0,999 y ocho valores de $r$ entre 0,001 y 0,9999. El mayor residuo normalizado, con escala $\max(1,|L|,|R|)$ en las ecuaciones adimensionales, fue $8.3\times10^{-13}$ redondeado hacia arriba. Estas comprobaciones acompañan las demostraciones algebraicas.

### Discrepancia de signo en (2.31)

$$
\begin{array}{ll}
\text{Publicado, primer miembro de (2.31):} &
p_{4*}-p_0=+\dfrac{4\epsilon(3-\epsilon)}{9(1-\epsilon)^2}u_0^2\quad(\rho=1),\\[6pt]
\text{Derivado de (2.5) y (2.29), en SI:} &
p_0-p_{4*}=\dfrac{4\rho\epsilon(3-\epsilon)}{9(1-\epsilon)^2}u_0^2 .
\end{array}
$$

El PDF adjunto, p. 248, imprime $p_4-p_0$ con signo positivo. Bernoulli impone $p_4<p_0$ si el bypass se acelera. Al evaluar $(b_*^2-1)/2$ se obtiene el módulo publicado. Intercambiar el orden del salto, como en la segunda línea, concuerda con (2.5), con el descenso de superficie de §2.1 y con (2.33).

$$
p_{5*}-p_{4*}=\frac{8\rho\epsilon}{9(1-\epsilon)}u_0^2 . \qquad (2.31)\text{, segunda igualdad}
$$

La segunda igualdad de (2.31) concuerda con (2.20) y (2.29). El signo cuestionado afecta solo al primer salto de presión. La reposición de $\rho$ es una conversión desde la convención explícita del artículo a SI.

## 9. Resumen de ecuaciones finales

| Bloque | Relación operativa | Interpretación |
|---|---|---|
| Entradas locales | $A,A_c,\rho,u_0,u_3$, con $0<A<A_c$ y $0<u_3<u_0$ en la rama activa | Geometría, escala de flujo y estado de carga. Usar límites analíticos en los bordes. |
| Bloqueo | $\epsilon=A/A_c$, $r=u_3/u_0$ | Parámetro geométrico y velocidad normalizada de estela. |
| Bypass y disco | $b=(1-r+\sqrt{\epsilon(1-r)^2+(1-\epsilon)^2r^2})/(1-\epsilon)$, $\alpha=r(b+r)/(b+2r-1)$, $u_4=bu_0$, $u_1=\alpha u_0$ | Rama de bypass acelerado de (2.23) y velocidad del disco de (2.9). |
| Áreas | $A_0=A\alpha$, $A_3=A_c(b-1)/(b-r)$, $A_4=A_c-A_3$ | Geometría del tubo de corriente y bypass. |
| Fuerza y potencia | $F=\rho A(u_4^2-u_3^2)/2$, $P=Fu_1$ | Fuerza axial del agua sobre el rotor y potencia mecánica ideal. |
| Presiones y mezcla | $p_0-p_4=\rho(u_4^2-u_0^2)/2$, $p_5-p_4=\rho(u_4-u_0)(u_0-u_3)$, $P_{\rm ref}=Fu_0$ | Caída previa a la mezcla, recuperación posterior y potencia de referencia cuando se alcanza el corte 5. |
| Óptimo a $u_0$ fijo | $r_*=1/3$, $\alpha_*=2/[3(1+\epsilon)]$, $b_*=(3+\epsilon)/[3(1-\epsilon)]$, $C_{P,\max}=16/[27(1-\epsilon)^2]$ | Máximo local de §2.1. |
| Validez en superficie libre | $(u_4^2-u_0^2)/(2gh)\ll1$ | Evalúa el descenso relativo en el punto de operación. En el óptimo devuelve (2.33). |
| Óptimo con control de salida | $u_4=\sqrt{2g\zeta_0}$, resolver (R11) en $0<y<1$ y evaluar (R12) | Cierre de §2.2 con velocidad de bypass impuesta por el desnivel. |

## Referencia primaria

Garrett, C. y Cummins, P. (2007). *The efficiency of a turbine in a tidal channel*. Journal of Fluid Mechanics, **588**, 243–251. Se consultó el PDF original adjunto, en especial pp. 244–250. [DOI 10.1017/S0022112007007781](https://doi.org/10.1017/S0022112007007781).
