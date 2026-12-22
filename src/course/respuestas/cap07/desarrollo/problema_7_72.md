*Planteo.*
En la figura 7.137, la fuente $3u(t)$ ($+$ arriba) está en la entrada no inversora del amplificador operacional, cuya salida está unida a la entrada inversora: es un seguidor de tensión.
La salida alimenta el capacitor $C$, con $v$ ($+$ del lado de la salida), en serie con el resistor $R$ a tierra, recorrido por $i_o$ hacia abajo.
Se pide $i_o$ con $v(0) = -2\,\text{V}$, $R = 10\,\text{k}\Omega$ y $C = 10\,\mu\text{F}$.

*Ecuaciones.*
Para $t > 0$ la salida del seguidor es una fuente ideal de 3 V, y $C$ y $R$ forman un RC serie:

$$
v(0) = -2\,\text{V},
\qquad
v(\infty) = 3\,\text{V},
\qquad
\tau = RC = 10 \times 10^3 \cdot 10 \times 10^{-6}
$$

La corriente es la misma en el capacitor y en el resistor; por la LTK en la malla de salida,

$$
i_o = \frac{3 - v}{R}
$$

*Solución.*

$$
\tau = 0.1\,\text{s},
\qquad
v(t) = 3 + (-2 - 3)e^{-10t} = 3 - 5e^{-10t}\,\text{V}
$$

$$
i_o(t) = \frac{5e^{-10t}}{10^4}\,\text{A} = 0.5e^{-10t}\,\text{mA}, \quad t > 0
$$

con $i_o(0^+) = (3 + 2)/10\,\text{k}\Omega = 0.5\,\text{mA}$ e $i_o(\infty) = 0$.

*Verificación.*
La corriente del capacitor, $C\,dv/dt = 10 \times 10^{-6} \cdot 50e^{-10t} = 0.5e^{-10t}\,\text{mA}$, coincide con $i_o$, como corresponde a dos elementos en serie.
