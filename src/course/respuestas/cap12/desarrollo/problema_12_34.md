*Planteo.*
En el esquema, un generador trifásico balanceado con 220 V eficaces de línea alimenta, sin impedancia de línea, una estrella de $10 - j16\,\Omega$ por fase (resistor de 10 Ω y reactancia capacitiva de 16 Ω en serie).
Se piden la corriente de línea y la potencia compleja que absorbe la carga.

*Ecuaciones.*
Cada fase recibe $V_p = 220/\sqrt{3} = 127.017\,\text{V}$, con $\mathbf{Z}_Y = 10 - j16 = 18.868\angle -57.9946^\circ\,\Omega$:

$$
I_L = \frac{V_p}{|\mathbf{Z}_Y|}, \qquad \mathbf{S} = 3\,\frac{V_p^2}{\mathbf{Z}_Y^*}
$$

*Solución.*

$$
I_L = \frac{127.017}{18.868} = 6.73189\,\text{A}
$$

$$
\mathbf{S} = \frac{3 \cdot 127.017^2}{10 + j16} = 1359.55 - j2175.28 = 2565.19\angle -57.9946^\circ\,\text{VA}
$$

La reactiva es negativa: la carga es capacitiva y entrega reactiva a la red.

*Verificación.*
Con la corriente: $3I_L^2\mathbf{Z}_Y = 3 \cdot 6.73189^2\,(10 - j16) = 1359.55 - j2175.28\,\text{VA}$.
Con las magnitudes de línea: $\sqrt{3}\,V_LI_L = \sqrt{3} \cdot 220 \cdot 6.73189 = 2565.19\,\text{VA} = |\mathbf{S}|$.
La netlist de la caja simula las tres fases.
