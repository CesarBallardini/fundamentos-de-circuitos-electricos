*Planteo.*
En la figura 14.89, la fuente $\mathbf{V}_i$ llega por el resistor de 6 Ω a un nodo del que bajan el resistor de 4 Ω y la rama del capacitor de 4 µF en serie con la bobina de 1 mH; $\mathbf{V}_o$ es la tensión de esa rama.
Se piden el ancho de banda y la frecuencia central del rechazabanda.

*Ecuaciones.*
Vista desde la rama LC, la fuente con los dos resistores equivale a su Thevenin:

$$
\mathbf{V}_{Th} = \frac{4}{6 + 4}\,\mathbf{V}_i = 0.4\,\mathbf{V}_i,
\qquad
R_{Th} = 6 \parallel 4 = \frac{6 \cdot 4}{10} = 2.4\,\Omega
$$

y queda un RLC en serie con la salida en la rama LC:

$$
\mathbf{H}(s) = 0.4\,\frac{s^2 + 1/(LC)}{s^2 + s\,R_{Th}/L + 1/(LC)},
\qquad
\omega_0 = \frac{1}{\sqrt{LC}},
\qquad
B = \frac{R_{Th}}{L}
$$

*Solución.*

$$
\omega_0 = \frac{1}{\sqrt{10^{-3} \cdot 4 \times 10^{-6}}} = 15811.4\,\text{rad/s},
\qquad
B = \frac{2.4}{10^{-3}} = 2400\,\text{rad/s}
$$

En hertz, $f_0 = 2516.46\,\text{Hz}$ y $B = 381.972\,\text{Hz}$; la función queda

$$
\mathbf{H}(s) = \frac{0.4s^2 + 10^8}{s^2 + 2400s + 2.5 \times 10^8}
$$

*Verificación.*
Por otro camino, el circuito completo en $\omega = 10^4\,\text{rad/s}$: la rama LC vale $j10 - j25 = -j15\,\Omega$, en paralelo con 4 Ω da $\mathbf{Z}_p$, y $\mathbf{Z}_p/(6 + \mathbf{Z}_p) = 0.390016 - j0.0624025$, el mismo valor que la fórmula.
Casos límite: en cd y a frecuencia muy alta la rama LC es un circuito abierto y $\mathbf{H} \to 0.4$, el divisor resistivo; en $\omega_0$ es un cortocircuito y $\mathbf{H} = 0$.
Las frecuencias donde $|\mathbf{H}| = 0.4/\sqrt{2}$, halladas numéricamente, son 14656.9 y 17056.9 rad/s: su diferencia es 2400 rad/s y su media geométrica, $\omega_0$.
El apéndice G imprime $B = 2.408\,\text{krad/s}$: el ancho es $R/L = 2.4\,\text{krad/s}$, con los 2.4 Ω del equivalente de Thevenin, y las frecuencias de media potencia calculadas numéricamente dan el mismo valor.
La netlist de la caja simula el circuito y da los mismos $\omega_0$ y $f_0$.
