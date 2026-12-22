*Planteo.*
Es el circuito del problema 7.49 (figura 7.116): el pulso $i_s$ de 2 A entre $t = 0$ y $t = 1\,\text{s}$, en paralelo con el resistor de 4 Ω, alimenta por el de 6 Ω el capacitor de 0.5 F, con $v$ ($+$ arriba) y $v(0) = 0$.
Se pide $v(t)$ por simulación; en lugar de PSpice se usa ngspice, con la netlist de la caja de código.

*Ecuaciones.*
En la netlist, la fuente $I_1$ entra al nodo $a$, del que bajan $R_4$ y sale $R_6$ hacia el nodo $b$, donde está $C_1$; $v = v(b)$.
El pulso se escribe como una fuente lineal por tramos (PWL) con flancos de 1 ns, y un análisis `.tran` de 12 s mide $v(b)$ en $t = 1\,\text{s}$ y en dos instantes de la descarga, 3.5 s y 11 s.
De los dos últimos se obtiene la constante de tiempo:

$$
\tau = \frac{11 - 3.5}{\ln\left[v(3.5)/v(11)\right]}
$$

*Solución.*
La simulación da $v(1) = 1.45015\,\text{V}$, $v(3.5) = 0.879563\,\text{V}$ y $v(11) = 0.196257\,\text{V}$, de modo que $\tau = 7.5/\ln 4.48169 = 5.0\,\text{s}$.
Con esos valores, la respuesta es la del problema 7.49:

$$
v(t) = 8 - 8e^{-t/5}\,\text{V}\ (0 < t < 1),
\qquad
v(t) = 1.45e^{-(t-1)/5}\,\text{V}\ (t > 1)
$$

*Verificación.*
La solución analítica del problema 7.49 da $v(1) = 8(1 - e^{-0.2}) = 1.450154\,\text{V}$, $v(3.5) = 1.450154e^{-0.5} = 0.879563\,\text{V}$ y $v(11) = 1.450154e^{-2} = 0.196257\,\text{V}$, los mismos valores que la simulación, y $\tau = (4 + 6) \cdot 0.5 = 5\,\text{s}$.
