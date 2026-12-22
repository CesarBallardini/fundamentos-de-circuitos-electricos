*Planteo.*
Es el circuito del problema 7.65 (figura 7.130): el pulso $v_s$ de 10 V entre $t = 0$ y $t = 1\,\text{s}$ alimenta por el resistor de 5 Ω el nodo $a$, del que bajan el resistor de 20 Ω y el inductor de 2 H, con $i$ hacia abajo.
Se pide $i(t)$ por simulación; en lugar de PSpice se usa ngspice, con la netlist de la caja de código.

*Ecuaciones.*
En la netlist, la fuente $V_1$ es una fuente lineal por tramos (PWL) con flancos de 1 ns, y una fuente de 0 V en serie con el inductor mide $i$.
Un análisis `.tran` de 4 s mide $i$ en $t = 1\,\text{s}$ y en dos instantes de la descarga, 1.5 s y 3 s, y de estos dos últimos se obtiene la constante de tiempo:

$$
\tau = \frac{3 - 1.5}{\ln\left[i(1.5)/i(3)\right]}
$$

*Solución.*
La simulación da $i(1) = 1.72933\,\text{A}$, $i(1.5) = 0.636185\,\text{A}$ e $i(3) = 0.0316737\,\text{A}$, de modo que $\tau = 1.5/\ln 20.0856 = 0.5\,\text{s}$.
Con esos valores, la respuesta es la del problema 7.65:

$$
i(t) = 2 - 2e^{-2t}\,\text{A}\ (0 < t < 1),
\qquad
i(t) = 1.729e^{-2(t-1)}\,\text{A}\ (t > 1)
$$

*Verificación.*
La solución analítica del problema 7.65 da $i(1) = 2(1 - e^{-2}) = 1.729329\,\text{A}$, $i(1.5) = 1.729329e^{-1} = 0.636185\,\text{A}$ e $i(3) = 1.729329e^{-4} = 0.0316738\,\text{A}$, y $\tau = 2/(5 \parallel 20) = 0.5\,\text{s}$, los mismos valores que la simulación.
