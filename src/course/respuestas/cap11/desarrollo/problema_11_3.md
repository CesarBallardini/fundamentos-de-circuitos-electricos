*Planteo.*
La carga es el resistor de 60 Ω en paralelo con el capacitor de 90 µF, y la fuente $v_s(t) = 40\cos 2000t\,\text{V}$ queda aplicada sobre los dos (esquema propio).
Se pide la potencia promedio que recibe la carga; el fasor de la fuente es de pico, $\mathbf{V}_s = 40\angle 0^\circ\,\text{V}$, y $P = \tfrac{1}{2}\operatorname{Re}(\mathbf{V}_s\mathbf{I}^*)$.

*Ecuaciones.*
A $\omega = 2000\,\text{rad/s}$, el capacitor vale

$$
\mathbf{Z}_C = \frac{1}{j\omega C} = \frac{1}{j \cdot 2000 \cdot 90 \times 10^{-6}} = -j5.55556\,\Omega
$$

La corriente de la fuente es la suma de las de las dos ramas, $\mathbf{I} = \mathbf{V}_s/60 + \mathbf{V}_s/\mathbf{Z}_C$.

*Solución.*

$$
\mathbf{I} = 0.666667 + j7.2 = 7.2308\angle 84.7099^\circ\,\text{A}
$$

$$
P = \tfrac{1}{2}\operatorname{Re}(\mathbf{V}_s\mathbf{I}^*) = \tfrac{1}{2} \cdot 40 \cdot 0.666667 = 13.3333\,\text{W}
$$

*Verificación.*
Sólo el resistor disipa, y tiene aplicada toda la tensión de la fuente: $P = \tfrac{1}{2}V_m^2/R = \tfrac{1}{2} \cdot 40^2/60 = 13.3333\,\text{W}$, sin depender del capacitor.
La potencia compleja de la fuente es $\tfrac{1}{2}\mathbf{V}_s\mathbf{I}^* = 13.3333 - j144\,\text{VA}$, y la parte reactiva coincide con la del capacitor, $-\tfrac{1}{2} \cdot 7.2^2 \cdot 5.55556 = -144\,\text{VAR}$.
La netlist de la caja simula la carga a $f = 2000/(2\pi)\,\text{Hz}$ y da la misma potencia.
