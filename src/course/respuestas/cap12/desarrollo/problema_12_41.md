*Planteo.*
En el esquema, un sistema trifásico de 400 V eficaces de línea alimenta una delta balanceada $\mathbf{Z}_\Delta$ que toma en total 5 kW con factor de potencia 0.8 en atraso.
Se pide la corriente de línea.

*Ecuaciones.*
La potencia de una carga trifásica balanceada, en cualquier conexión, se escribe con las magnitudes de línea:

$$
P = \sqrt{3}\,V_LI_L\,\text{fp} \quad \Rightarrow \quad I_L = \frac{P}{\sqrt{3}\,V_L\,\text{fp}}
$$

*Solución.*

$$
I_L = \frac{5000}{\sqrt{3} \cdot 400 \cdot 0.8} = 9.0211\,\text{A}
$$

*Verificación.*
Por rama de la delta: cada una toma $5000/3 = 1666.67\,\text{W}$ a la tensión de línea, con corriente de fase $I_p = I_L/\sqrt{3} = 5.20833\,\text{A}$, y $V_LI_p\,\text{fp} = 400 \cdot 5.20833 \cdot 0.8 = 1666.67\,\text{W}$.
De paso, $|\mathbf{Z}_\Delta| = 400/5.20833 = 76.8\,\Omega$.
