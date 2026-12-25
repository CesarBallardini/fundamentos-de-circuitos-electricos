*Planteo.*
La figura 11.68 muestra dos redes vistas desde sus terminales de la izquierda.
En a), el resistor de 4 Ω en serie llega a un nodo del que bajan la reactancia de $-j2\,\Omega$ y la rama de $j5\,\Omega$ seguida de otra de $-j2\,\Omega$.
En b), entre los terminales está el resistor de 1 Ω, y en paralelo con él la reactancia de $-j1\,\Omega$ en serie con el paralelo de $j2\,\Omega$ y la rama $4 + j1\,\Omega$.
Se pide el factor de potencia de cada red, adelantado o atrasado.

*Ecuaciones.*
Una red pasiva recorrida por cualquier corriente absorbe $\mathbf{S} = |\mathbf{I}|^2\mathbf{Z}$, que tiene el ángulo de su impedancia de entrada:

$$
\text{fp} = \cos(\angle\mathbf{Z}),
$$

adelantado si $\angle\mathbf{Z} < 0$ (reactancia capacitiva) y atrasado si $\angle\mathbf{Z} > 0$.

*Solución.*
a) La rama de la derecha vale $j5 - j2 = j3\,\Omega$, y

$$
\mathbf{Z}_a = 4 + (-j2) \parallel (j3) = 4 + \frac{6}{j1} = 4 - j6 = 7.2111\angle -56.3099^\circ\,\Omega
$$

$$
\text{fp}_a = \cos(-56.3099^\circ) = 0.5547\ \text{(adelantado)}
$$

b) $j2 \parallel (4 + j1) = 0.64 + j1.52\,\Omega$; con la reactancia en serie, $0.64 + j0.52\,\Omega$; en paralelo con 1 Ω:

$$
\mathbf{Z}_b = 1 \parallel (0.64 + j0.52) = 0.445946 + j0.175676 = 0.479301\angle 21.5014^\circ\,\Omega
$$

$$
\text{fp}_b = \cos 21.5014^\circ = 0.930408\ \text{(atrasado)}
$$

*Verificación.*
Por admitancias en b): $\mathbf{Y}_b = 1 + 1/(0.64 + j0.52) = 1.94118 - j0.764706\,\text{S}$, de ángulo $-21.5014^\circ$, que es el opuesto del de $\mathbf{Z}_b$ y da el mismo fp; la susceptancia negativa indica una red inductiva, es decir, atrasada.
En a), $\text{fp} = R/|\mathbf{Z}| = 4/\sqrt{52} = 0.5547$.
La netlist de la caja inyecta 1 A en cada red y da las mismas impedancias.
