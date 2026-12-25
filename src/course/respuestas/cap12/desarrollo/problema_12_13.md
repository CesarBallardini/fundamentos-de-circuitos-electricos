*Planteo.*
En la figura 12.46, tres fuentes en estrella de $110\angle 0^\circ$, $110\angle -120^\circ$ y $110\angle 120^\circ\,\text{V}$ eficaces ($-$ en el neutro, secuencia abc) alimentan por líneas de 2 Ω una delta de $9 - j6\,\Omega$ por rama.
Se piden la corriente de línea $I_L$ y la potencia promedio que recibe la carga (sin la de las líneas).

*Ecuaciones.*
La delta pasa a estrella: $\mathbf{Z}_\Delta/3 = 3 - j2\,\Omega$ por fase, en serie con la línea, así que el equivalente por fase tiene $5 - j2 = 5.38516\angle -21.8014^\circ\,\Omega$:

$$
\mathbf{I}_a = \frac{\mathbf{V}_{an}}{\mathbf{Z}_l + \mathbf{Z}_\Delta/3}, \qquad P = 3\,I_L^2 \operatorname{Re}(\mathbf{Z}_\Delta/3)
$$

*Solución.*

$$
\mathbf{I}_a = \frac{110\angle 0^\circ}{5.38516\angle -21.8014^\circ} = 20.4265\angle 21.8014^\circ = 18.9655 + j7.58621\,\text{A}
$$

$I_L = 20.4265\,\text{A}$ y

$$
P = 3 \cdot 20.4265^2 \cdot 3 = 3755.17\,\text{W}
$$

*Verificación.*
Por las ramas de la delta: la corriente de fase es $\mathbf{I}_{AB} = \mathbf{I}_a/(\sqrt{3}\angle -30^\circ) = 11.7932\angle 51.8014^\circ\,\text{A}$ y $3 \cdot 11.7932^2 \cdot 9 = 3755.17\,\text{W}$.
Balance: las fuentes entregan $3 \cdot 110\,\mathbf{I}_a^* = 6258.62 - j2503.45\,\text{VA}$; las líneas disipan $3 \cdot 20.4265^2 \cdot 2 = 2503.45\,\text{W}$ y la carga absorbe $3755.17 - j2503.45\,\text{VA}$.
La respuesta impresa en el apéndice G, 3744 W, no se obtiene ni con la $I_L$ redondeada a 20.43 A (que da 3756.5 W).
La netlist de la caja simula el circuito y da la misma potencia.
