*Planteo.*
En la figura 9.66, entre los terminales de entrada están el inductor de 0.5 H y, en paralelo con él, la rama del capacitor de 1/4 F en serie con el resistor de 5 Ω.
Se pide $\mathbf{Z}_{\text{en}}$ a $\omega = 10\,\text{rad/s}$.

*Ecuaciones.*

$$
j\omega L = j \cdot 10 \cdot 0.5 = j5\,\Omega,
\qquad
\frac{1}{j\omega C} = \frac{1}{j \cdot 10 \cdot 0.25} = -j0.4\,\Omega
$$

$$
\mathbf{Z}_{\text{en}} = j5 \parallel (5 - j0.4) = \frac{j5\,(5 - j0.4)}{5 + j4.6}
$$

*Solución.*

$$
\mathbf{Z}_{\text{en}} = \frac{2 + j25}{5 + j4.6} = \frac{25.0799\angle 85.4261^\circ}{6.79412\angle 42.6141^\circ} = 3.69141\angle 42.8120^\circ = 2.70797 + j2.50867\,\Omega
$$

*Verificación.*
Por admitancias: $1/(j5) = -j0.2\,\text{S}$ y $1/(5 - j0.4) = 0.198728 + j0.0158983\,\text{S}$ suman $0.198728 - j0.184102 = 0.270899\angle -42.8120^\circ\,\text{S}$, la inversa de $3.69141\angle 42.8120^\circ\,\Omega$.
Caso límite: sin el capacitor (reactancia nula) el paralelo sería $j5 \parallel 5 = 2.5 + j2.5\,\Omega$; la pequeña reactancia de $-j0.4\,\Omega$ lo corre apenas, a $2.70797 + j2.50867\,\Omega$.
La netlist de la caja inyecta 1 A a 10 rad/s y da la misma impedancia.
