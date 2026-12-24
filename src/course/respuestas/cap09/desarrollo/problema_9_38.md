*Planteo.*
En la figura 9.45 *a*), la fuente $10\cos(3t + 45^\circ)\,\text{A}$ (flecha hacia arriba) alimenta el resistor de 4 Ω y el capacitor de 1/6 F en paralelo; $i$ baja por el resistor y $v$ es la tensión común, con el $+$ arriba.
En la figura 9.45 *b*), la fuente $50\cos 4t\,\text{V}$ alimenta dos ramas en paralelo: 4 Ω con 1/12 F, por la que baja $i$, y 8 Ω con 3 H, donde $v$ es la tensión del inductor, con el $+$ arriba.
Se piden $i(t)$ y $v(t)$ en cada circuito.

*Ecuaciones.*
a) Con $\omega = 3\,\text{rad/s}$, el capacitor vale $1/(j3 \cdot 1/6) = -j2\,\Omega$, y

$$
\mathbf{V} = \mathbf{I}_s\,(4 \parallel -j2),
\qquad
\mathbf{I} = \frac{\mathbf{V}}{4},
\qquad
\mathbf{I}_s = 10\angle 45^\circ\,\text{A}
$$

b) Con $\omega = 4\,\text{rad/s}$, el capacitor vale $1/(j4/12) = -j3\,\Omega$ y el inductor $j12\,\Omega$; cada rama tiene la tensión de la fuente:

$$
\mathbf{I} = \frac{50}{4 - j3},
\qquad
\mathbf{V} = 50\,\frac{j12}{8 + j12}
$$

*Solución.*
a) $4 \parallel -j2 = -j8/(4 - j2) = 0.8 - j1.6 = 1.78885\angle -63.4349^\circ\,\Omega$, así que

$$
\mathbf{V} = 17.8885\angle -18.4349^\circ\,\text{V},
\qquad
\mathbf{I} = 4.47214\angle -18.4349^\circ\,\text{A}
$$

$$
v(t) = 17.89\cos(3t - 18.43^\circ)\,\text{V},
\qquad
i(t) = 4.472\cos(3t - 18.43^\circ)\,\text{A}
$$

b) $4 - j3 = 5\angle -36.8699^\circ$ y $8 + j12 = 14.4222\angle 56.3099^\circ$:

$$
\mathbf{I} = 10\angle 36.8699^\circ\,\text{A},
\qquad
\mathbf{V} = \frac{600\angle 90^\circ}{14.4222\angle 56.3099^\circ} = 41.6025\angle 33.6901^\circ\,\text{V}
$$

$$
i(t) = 10\cos(4t + 36.87^\circ)\,\text{A},
\qquad
v(t) = 41.6\cos(4t + 33.69^\circ)\,\text{V}
$$

*Verificación.*
a) LCK en el nodo superior: la corriente del capacitor es $\mathbf{V}/(-j2) = 2.82843 + j8.48528\,\text{A}$, y con la del resistor, $4.24264 - j1.41421\,\text{A}$, suma $7.07107 + j7.07107 = 10\angle 45^\circ\,\text{A}$, la de la fuente.
b) Balance de potencia media: la rama inductiva lleva $50/(8 + j12) = 1.92308 - j2.88462\,\text{A}$; los resistores absorben $\tfrac{1}{2} \cdot 10^2 \cdot 4 = 200\,\text{W}$ y $\tfrac{1}{2} \cdot 3.46688^2 \cdot 8 = 48.0769\,\text{W}$, y la fuente entrega $\tfrac{1}{2} \cdot 50 \cdot (8 + 1.92308) = 248.077\,\text{W}$.
La netlist de la caja simula los dos circuitos y da los fasores de las cuatro funciones del tiempo.
