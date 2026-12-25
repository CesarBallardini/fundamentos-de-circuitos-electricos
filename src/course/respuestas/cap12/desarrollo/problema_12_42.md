*Planteo.*
En el esquema, un generador trifásico balanceado entrega 7.2 kW a una estrella con 30 Ω y una reactancia capacitiva de 40 Ω en serie por fase ($30 - j40\,\Omega$).
Se piden la corriente de línea $I_L$ y la tensión de línea $V_L$.

*Ecuaciones.*
Sólo la resistencia absorbe potencia activa, y en estrella la corriente de línea es la de fase:

$$
P = 3\,I_L^2 R, \qquad V_p = I_L\,|\mathbf{Z}_Y|, \qquad V_L = \sqrt{3}\,V_p
$$

con $|\mathbf{Z}_Y| = |30 - j40| = 50\,\Omega$.

*Solución.*
Cada fase disipa $7200/3 = 2400\,\text{W}$:

$$
I_L = \sqrt{\frac{2400}{30}} = 8.94427\,\text{A}, \qquad V_p = 8.94427 \cdot 50 = 447.214\,\text{V}, \qquad V_L = \sqrt{3} \cdot 447.214 = 774.597\,\text{V}
$$

*Verificación.*
Con las magnitudes de línea y $\text{fp} = 30/50 = 0.6$: $\sqrt{3}\,V_LI_L\,\text{fp} = \sqrt{3} \cdot 774.597 \cdot 8.94427 \cdot 0.6 = 7200\,\text{W}$.
La reactiva de la carga es $-3 \cdot 8.94427^2 \cdot 40 = -9600\,\text{var}$, y $\sqrt{7200^2 + 9600^2} = 12\,000\,\text{VA} = \sqrt{3}\,V_LI_L$.
