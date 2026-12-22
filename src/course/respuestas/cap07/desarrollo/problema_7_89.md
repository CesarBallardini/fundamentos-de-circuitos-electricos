*Planteo.*
En el esquema, el pulso $v_i$ de duración $T = 10\,\mu\text{s}$ alimenta el resistor de 200 kΩ en serie con el inductor $L$, y la salida $v_o$ se toma en el inductor.
El circuito diferencia el pulso si $\tau < 0.1T$; se pide el valor máximo de $L$.

*Ecuaciones.*
La constante de tiempo del RL serie es $\tau = L/R$, y la condición del diferenciador es

$$
\frac{L}{R} < 0.1T
\quad\Rightarrow\quad
L < 0.1TR
$$

*Solución.*

$$
L_{max} = 0.1 \cdot 10 \times 10^{-6} \cdot 200 \times 10^3 = 0.2\,\text{H}
$$

*Verificación.*
Con $L = 0.2\,\text{H}$, $\tau = 0.2/(200 \times 10^3) = 1\,\mu\text{s}$, que es exactamente $0.1T$; un valor menor de $L$ da $\tau < 0.1T$.
Unidades: $\text{s} \cdot \Omega = \text{s} \cdot \text{V}/\text{A} = \text{H}$.
