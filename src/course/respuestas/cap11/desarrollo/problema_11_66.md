*Planteo.*
En la figura 11.85, la fuente $4\angle 45^\circ\,\text{V}$ ($+$ arriba) alimenta, por la impedancia de entrada $4 + j3\,\text{k}\Omega$, la entrada inversora de un amplificador operacional cuya entrada no inversora va a la referencia.
La realimentación, de la salida a la entrada inversora, es $2 + j4\,\text{k}\Omega$, y la salida alimenta la carga de 6 kΩ en serie con $-j2\,\text{k}\Omega$.
Se pide la potencia promedio en el resistor de 6 kΩ.
El fasor sin rótulo se toma eficaz, como hace el libro desde la sección 11.4; con el fasor de pico la potencia es la mitad.

*Ecuaciones.*
La entrada inversora es tierra virtual: es un amplificador inversor, y la carga no cambia la salida de un amplificador ideal.

$$
\mathbf{V}_o = -\frac{2 + j4}{4 + j3}\,\mathbf{V}_s,
\qquad
\mathbf{I} = \frac{\mathbf{V}_o}{6 - j2\,\text{k}\Omega},
\qquad
P = I_{rms}^2 \cdot 6\,\text{k}\Omega
$$

*Solución.*
La ganancia es $-(2 + j4)/(4 + j3) = -0.8 - j0.4 = 0.894427\angle -153.435^\circ$:

$$
\mathbf{V}_o = 3.57771\angle -108.435^\circ\,\text{V},
\qquad
\mathbf{I} = \frac{3.57771\angle -108.435^\circ}{6.32456\angle -18.4349^\circ\,\text{k}\Omega} = 0.565685\angle -90^\circ\,\text{mA}
$$

$$
P = (0.565685 \times 10^{-3})^2 \cdot 6000 = 1.92\,\text{mW}
$$

*Verificación.*
Por la corriente de entrada: $\mathbf{V}_s/(4 + j3) = 0.8\angle 8.1301^\circ\,\text{mA}$ recorre también la realimentación, y $|\mathbf{V}_o| = 0.8 \cdot |2 + j4| = 0.8 \cdot 4.47214 = 3.57771\,\text{V}$, el mismo módulo.
En potencia: $P = |\mathbf{V}_o|^2 \cdot 6/|6 - j2|^2 = 12.8 \cdot 6/40 = 1.92\,\text{mW}$.
La netlist de la caja simula el circuito y da la misma potencia.
