*Planteo.*
En la figura 11.45, la fuente $i_s = 5\cos 40t\,\text{A}$, con la flecha hacia arriba, inyecta su corriente en el nodo superior $a$, del que bajan el inductor de 7.5 mH y el resistor de 12 Ω.
De $a$, el capacitor de 40 mF y el resistor de 8 Ω en serie llevan a la carga $\mathbf{Z}$, que baja a la referencia.
Se piden la carga de máxima transferencia y la potencia máxima; el fasor de la fuente es de pico, $\mathbf{I}_s = 5\angle 0^\circ\,\text{A}$.

*Ecuaciones.*
A $\omega = 40\,\text{rad/s}$: $j\omega L = j0.3\,\Omega$ y $1/(j\omega C) = 1/(j1.6) = -j0.625\,\Omega$.
El inductor y el resistor de 12 Ω forman

$$
\mathbf{Z}_p = j0.3 \parallel 12 = 0.00749532 + j0.299813\,\Omega
$$

Sin la carga, por el capacitor y el resistor de 8 Ω no circula corriente, y $\mathbf{V}_{Th} = \mathbf{I}_s\mathbf{Z}_p$.
Con la fuente de corriente abierta, la carga ve $\mathbf{Z}_p$ en serie con $-j0.625\,\Omega$ y 8 Ω.

*Solución.*

$$
\mathbf{V}_{Th} = 5\,\mathbf{Z}_p = 0.0374766 + j1.49906 = 1.49953\angle 88.5679^\circ\,\text{V}
$$

$$
\mathbf{Z}_{Th} = \mathbf{Z}_p - j0.625 + 8 = 8.0075 - j0.325187\,\Omega,
\qquad
\mathbf{Z} = \mathbf{Z}_{Th}^* = 8.0075 + j0.325187\,\Omega
$$

$$
P_{máx} = \frac{|\mathbf{V}_{Th}|^2}{8R_{Th}} = \frac{1.49953^2}{8 \cdot 8.0075} = 35.1014\,\text{mW}
$$

*Verificación.*
División de corriente directa con la carga conectada: la rama de la carga vale $-j0.625 + 8 + \mathbf{Z} = 16.015\,\Omega$, y recibe

$$
\mathbf{I}_Z = 5\,\frac{\mathbf{Z}_p}{\mathbf{Z}_p + 16.015} = 0.093633\angle 88.5679^\circ\,\text{A}
$$

con lo que $\tfrac{1}{2} \cdot 0.093633^2 \cdot 8.0075 = 35.1014\,\text{mW}$.
La netlist de la caja calcula $\mathbf{V}_{Th}$ y $\mathbf{Z}_{Th}$ con dos copias del circuito y da los mismos valores.
