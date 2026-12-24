*Planteo.*
En el esquema, la fuente $v = 10\cos 2t\,\text{V}$ alimenta en serie el resistor de 80 Ω, el inductor de 240 mH y el capacitor de 5 mF; $i$ sale por el terminal positivo de la fuente.
Se pide $i(t)$ en estado estable.

*Ecuaciones.*
Con $\omega = 2\,\text{rad/s}$, las impedancias son $R = 80\,\Omega$, $j\omega L = j0.48\,\Omega$ y $1/(j\omega C) = 1/(j0.01) = -j100\,\Omega$; en serie se suman:

$$
\mathbf{Z} = 80 + j0.48 - j100 = 80 - j99.52\,\Omega,
\qquad
\mathbf{I} = \frac{\mathbf{V}}{\mathbf{Z}},
\quad
\mathbf{V} = 10\angle 0^\circ\,\text{V}
$$

*Solución.*
$\mathbf{Z} = 127.688\angle -51.2056^\circ\,\Omega$, así que

$$
\mathbf{I} = \frac{10}{127.688\angle -51.2056^\circ} = 0.0783159\angle 51.2056^\circ\,\text{A},
\qquad
i(t) = 0.07832\cos(2t + 51.21^\circ)\,\text{A}
$$

El circuito es capacitivo: la corriente se adelanta a la tensión.

*Verificación.*
Balance de potencia media: el resistor absorbe $\tfrac{1}{2}|\mathbf{I}|^2 R = \tfrac{1}{2} \cdot 0.0783159^2 \cdot 80 = 0.245335\,\text{W}$, y la fuente entrega $\tfrac{1}{2} \cdot 10 \cdot 0.0783159\cos 51.2056^\circ = 0.245335\,\text{W}$.
LTK: $\mathbf{V}_R + \mathbf{V}_L + \mathbf{V}_C = (3.92536 + j4.88315) + (-0.0292989 + j0.0235522) + (6.10394 - j4.90670) = 10\,\text{V}$.
La netlist de la caja simula el circuito a 2 rad/s y da los mismos $\mathbf{Z}$ e $\mathbf{I}$.
