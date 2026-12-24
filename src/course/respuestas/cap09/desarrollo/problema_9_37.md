*Planteo.*
En la figura 9.44, entre los dos terminales están en paralelo el resistor de 4 Ω, el inductor de $j8\,\Omega$ y el capacitor de $-j10\,\Omega$.
Se pide la admitancia $\mathbf{Y}$ vista desde los terminales.

*Ecuaciones.*
En paralelo las admitancias se suman:

$$
\mathbf{Y} = \frac{1}{4} + \frac{1}{j8} + \frac{1}{-j10} = 0.25 - j0.125 + j0.1
$$

*Solución.*

$$
\mathbf{Y} = 0.25 - j0.025\,\text{S} = 0.2512\angle -5.711^\circ\,\text{S}
$$

La susceptancia neta es inductiva, porque la del inductor ($0.125\,\text{S}$) supera a la del capacitor ($0.1\,\text{S}$).

*Verificación.*
Con impedancias: $4 \parallel j8 = j32/(4 + j8) = 3.2 + j1.6\,\Omega$, y en paralelo con $-j10\,\Omega$ da $3.9604 + j0.39604\,\Omega = 3.98015\angle 5.71059^\circ\,\Omega$, cuya inversa es $0.251247\angle -5.71059^\circ\,\text{S}$.
La netlist de la caja aplica una fuente de prueba de 1 A y da la misma admitancia.
