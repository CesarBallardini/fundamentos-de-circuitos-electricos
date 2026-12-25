*Planteo.*
En el compensador de adelanto de la figura 14.111, la entrada $\mathbf{V}_i$ pasa por $R_1$ en paralelo con $C$, y la salida $\mathbf{V}_o$ es la tensión de $R_2$ a tierra.
Se pide la función de transferencia, con los elementos literales.

*Ecuaciones.*
El paralelo vale $\mathbf{Z}_1 = R_1 \parallel 1/(sC) = R_1/(1 + sR_1C)$, y el divisor de tensión da

$$
\mathbf{H}(s) = \frac{R_2}{R_2 + \mathbf{Z}_1} = \frac{R_2}{R_2 + R_1/(1 + sR_1C)}
$$

*Solución.*

$$
\mathbf{H}(s) = \frac{R_2(1 + sR_1C)}{R_1 + R_2 + sR_1R_2C}
$$

Tiene un cero en $-1/(R_1C)$ y un polo en $-(R_1 + R_2)/(R_1R_2C)$, más alejado del origen: entre los dos, la fase de la salida adelanta a la de la entrada.

*Verificación.*
Casos límite: en cd el capacitor es un circuito abierto y queda el divisor $R_2/(R_1 + R_2)$; a frecuencia muy alta pone $R_1$ en cortocircuito y $\mathbf{H} \to 1$.
Con datos supuestos, $R_1 = 10\,\text{k}\Omega$, $R_2 = 1\,\text{k}\Omega$ y $C = 1\,\mu\text{F}$ (cero en 100 rad/s, polo en 1100 rad/s), en $\omega = \sqrt{100 \cdot 1100} = 331.662\,\text{rad/s}$ la fórmula y el divisor con impedancias dan los dos $0.166667 + j0.251259$, con un adelanto de $56.4427^\circ = \arctan(\omega/100) - \arctan(\omega/1100)$, el máximo de este compensador.
