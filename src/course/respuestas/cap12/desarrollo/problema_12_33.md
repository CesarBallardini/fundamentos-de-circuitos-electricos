*Planteo.*
En el esquema, una fuente trifásica entrega 4800 VA a una estrella balanceada que trabaja con 208 V eficaces de fase y factor de potencia 0.9 en atraso.
Se piden la corriente de línea y la tensión de línea de la fuente (sin impedancia de línea, son las de la carga).

*Ecuaciones.*
En estrella la corriente de línea es la de fase, y la potencia aparente total es la de las tres fases:

$$
|\mathbf{S}| = 3V_pI_L, \qquad V_L = \sqrt{3}\,V_p
$$

El factor de potencia no cambia ninguna de las dos respuestas: sólo reparte $|\mathbf{S}|$ entre P y Q.

*Solución.*

$$
I_L = \frac{4800}{3 \cdot 208} = 7.69231\,\text{A}, \qquad V_L = \sqrt{3} \cdot 208 = 360.267\,\text{V}
$$

*Verificación.*
Con las magnitudes de línea: $\sqrt{3}\,V_LI_L = \sqrt{3} \cdot 360.267 \cdot 7.69231 = 4800\,\text{VA}$.
Con el factor de potencia, la carga toma $P = 4800 \cdot 0.9 = 4320\,\text{W}$ y $Q = 4800\sin(\arccos 0.9) = 2092.27\,\text{var}$, y $\sqrt{4320^2 + 2092.27^2} = 4800\,\text{VA}$.
