*Planteo.*
La figura 9.74 tiene dos redes, y se pide la admitancia de entrada de cada una a $\omega = 10^3\,\text{rad/s}$.
a) Un resistor de 60 Ω en serie con el paralelo del inductor de 20 mH y la rama del resistor de 60 Ω en serie con el capacitor de 12.5 µF.
b) Un capacitor de 20 µF en serie con un nodo del que bajan el resistor de 30 Ω, el resistor diagonal de 60 Ω y la rama del resistor de 40 Ω en serie con el inductor de 10 mH; el de 60 Ω termina en la esquina de abajo a la derecha, que es el nodo de referencia, así que queda en paralelo con el de 30 Ω.

*Ecuaciones.*
A 1000 rad/s: en a), $j\omega L = j20\,\Omega$ y $1/(j\omega C) = 1/(j0.0125) = -j80\,\Omega$; en b), $1/(j\omega C) = 1/(j0.02) = -j50\,\Omega$ y $j\omega L = j10\,\Omega$.

$$
\mathbf{Z}_a = 60 + j20 \parallel (60 - j80),
\qquad
\mathbf{Z}_b = -j50 + 30 \parallel 60 \parallel (40 + j10),
\qquad
\mathbf{Y}_{\text{en}} = \frac{1}{\mathbf{Z}}
$$

*Solución.*
a)

$$
j20 \parallel (60 - j80) = \frac{j20\,(60 - j80)}{60 - j60} = \frac{1600 + j1200}{60 - j60} = 3.33333 + j23.3333\,\Omega
$$

$$
\mathbf{Z}_a = 63.3333 + j23.3333\,\Omega,
\qquad
\mathbf{Y}_{\text{en}} = \frac{1}{\mathbf{Z}_a} = 0.0139024 - j0.00512195 = 14.8159\angle -20.2249^\circ\,\text{mS}
$$

b) El paralelo se arma con admitancias:

$$
\frac{1}{30} + \frac{1}{60} + \frac{1}{40 + j10} = 0.0333333 + 0.0166667 + 0.0235294 - j0.00588235 = 0.0735294 - j0.00588235\,\text{S}
$$

cuya inversa es $13.5135 + j1.08108\,\Omega$; con el capacitor,

$$
\mathbf{Z}_b = 13.5135 - j48.9189\,\Omega,
\qquad
\mathbf{Y}_{\text{en}} = \frac{1}{\mathbf{Z}_b} = 0.00524659 + j0.0189927 = 19.7040\angle 74.5576^\circ\,\text{mS}
$$

La red b) es capacitiva, dominada por el capacitor en serie; la a), inductiva.

*Verificación.*
En a), el ángulo de la admitancia es el opuesto del de $\mathbf{Z}_a = 67.4949\angle 20.2249^\circ\,\Omega$ y $1/67.4949 = 14.8159\,\text{mS}$.
En b), la parte real de $\mathbf{Y}_{\text{en}}$ es positiva, como en toda red pasiva, y el módulo $1/50.7511\,\Omega = 19.7040\,\text{mS}$ queda por debajo de $1/50 = 20\,\text{mS}$, el del capacitor solo.
La netlist de la caja simula las dos redes como copias independientes a 1000 rad/s, cada una con una fuente de prueba de 1 A, y da las mismas admitancias.
