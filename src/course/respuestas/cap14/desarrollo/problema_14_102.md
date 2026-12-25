*Planteo.*
En la figura 14.110, la fuente $\mathbf{V}_s$ con su resistencia $R_s$ alimenta el resistor $R = 4\,\text{k}\Omega$ en serie, y a la salida están en paralelo el capacitor $C = 40\,\text{nF}$ y la carga $R_L$.
Se pide la frecuencia de corte con a) $R_s = 0$ y $R_L$ infinita y b) $R_s = 1\,\text{k}\Omega$ y $R_L = 5\,\text{k}\Omega$.

*Ecuaciones.*
El capacitor ve el equivalente de Thevenin del resto del circuito, con $R_{Th} = (R_s + R) \parallel R_L$; queda un pasabajas de primer orden:

$$
\mathbf{H}(s) = \frac{R_L}{R_s + R + R_L}\,\frac{1}{1 + sR_{Th}C},
\qquad
f_c = \frac{1}{2\pi R_{Th}C}
$$

*Solución.*
a) $R_{Th} = R = 4\,\text{k}\Omega$:

$$
f_c = \frac{1}{2\pi \cdot 4000 \cdot 40 \times 10^{-9}} = 994.718\,\text{Hz}
$$

b) $R_{Th} = (1 + 4)\,\text{k}\Omega \parallel 5\,\text{k}\Omega = 2.5\,\text{k}\Omega$:

$$
f_c = \frac{1}{2\pi \cdot 2500 \cdot 40 \times 10^{-9}} = 1591.55\,\text{Hz}
$$

En b) la ganancia de cd baja a $R_L/(R_s + R + R_L) = 5/10 = 0.5$.

*Verificación.*
Caso límite de b): con $R_s \to 0$ y $R_L \to \infty$, $R_{Th} \to R$ y se recupera a); la carga en paralelo baja $R_{Th}$ y sube el corte, a costa de la ganancia.
La netlist de la caja simula los dos casos y da los mismos $f_c$, cada uno donde el módulo cae a $1/\sqrt{2}$ de su valor de cd.
