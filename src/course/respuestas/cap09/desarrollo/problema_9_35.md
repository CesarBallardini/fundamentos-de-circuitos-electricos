*Planteo.*
En la figura 9.42, la fuente $v_s = 50\cos 200t\,\text{V}$ alimenta en serie el resistor de 10 Ω, el capacitor de 5 mF y el inductor de 20 mH; $i$ sale por el terminal positivo de la fuente.
Se pide $i(t)$ en estado estable.

*Ecuaciones.*
Con $\omega = 200\,\text{rad/s}$: $1/(j\omega C) = 1/(j1) = -j1\,\Omega$ y $j\omega L = j4\,\Omega$, así que

$$
\mathbf{Z} = 10 - j1 + j4 = 10 + j3\,\Omega,
\qquad
\mathbf{I} = \frac{50\angle 0^\circ}{\mathbf{Z}}
$$

*Solución.*
$\mathbf{Z} = 10.4403\angle 16.6992^\circ\,\Omega$, así que

$$
\mathbf{I} = 4.78913\angle -16.6992^\circ\,\text{A},
\qquad
i(t) = 4.789\cos(200t - 16.7^\circ)\,\text{A}
$$

*Verificación.*
Balance de potencia media: el resistor absorbe $\tfrac{1}{2} \cdot 4.78913^2 \cdot 10 = 114.679\,\text{W}$, y la fuente entrega $\tfrac{1}{2} \cdot 50 \cdot 4.78913\cos 16.6992^\circ = 114.679\,\text{W}$.
La netlist de la caja simula el circuito a 200 rad/s y da el mismo fasor.
