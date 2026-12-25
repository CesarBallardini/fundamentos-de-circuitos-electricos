*Planteo.*
En la figura 11.43, la corriente $i$ entra a la red lineal por el terminal $a$, con $v$ entre $a$ ($+$) y $b$.
La impedancia de puerto dada es la de un resistor $R$ en paralelo con un capacitor $C$, con $R = 10\,\text{k}\Omega$ y $C = 200\,\text{nF}$, y la corriente es $i = 2\operatorname{sen}(377t + 22^\circ)\,\text{mA}$.
Se pide la potencia promedio que consume la red; la amplitud de 2 mA es de pico.

*Ecuaciones.*
Con la corriente de pico $I_m$, la potencia promedio sólo depende de la parte real de la impedancia:

$$
P = \tfrac{1}{2}I_m^2\operatorname{Re}(\mathbf{Z}_{ab}),
\qquad
\operatorname{Re}(\mathbf{Z}_{ab}) = |\mathbf{Z}_{ab}|\cos(\tan^{-1}\omega RC) = \frac{R}{1 + \omega^2R^2C^2}
$$

La fase de $22^\circ$ de la corriente no interviene.

*Solución.*
Con $\omega RC = 377 \cdot 10^4 \cdot 200 \times 10^{-9} = 0.754$:

$$
\mathbf{Z}_{ab} = \frac{10^4}{\sqrt{1 + 0.754^2}}\angle -\tan^{-1}0.754 = 7984.64\angle -37.0163^\circ = 6375.45 - j4807.09\,\Omega
$$

$$
P = \tfrac{1}{2}\,(2 \times 10^{-3})^2 \cdot 6375.45 = 12.7509\,\text{mW}
$$

*Verificación.*
Otro método: la impedancia dada es la de $R \parallel C$, $1/(1/R + j\omega C)$, y sólo el resistor consume.
La tensión de puerto tiene amplitud $|\mathbf{V}| = I_m|\mathbf{Z}_{ab}| = 15.9693\,\text{V}$, y $\tfrac{1}{2}|\mathbf{V}|^2/R = \tfrac{1}{2} \cdot 15.9693^2/10^4 = 12.7509\,\text{mW}$.
La netlist de la caja simula la fuente de corriente sobre $R \parallel C$ a $377\,\text{rad/s}$ y da la misma potencia.
