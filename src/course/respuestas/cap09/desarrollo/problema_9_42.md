*Planteo.*
En la figura 9.49, la fuente $60\operatorname{sen} 200t\,\text{V}$ alimenta en serie el resistor de 30 Ω, el paralelo del resistor de 50 Ω con el capacitor de 50 µF y el inductor de 0.1 H, cuya tensión es $v_o(t)$ con el $+$ arriba.
Se pide $v_o(t)$ en estado estable.

*Ecuaciones.*
La fuente en coseno es $60\cos(200t - 90^\circ)$, de fasor $60\angle -90^\circ\,\text{V}$.
Con $\omega = 200\,\text{rad/s}$, el capacitor vale $1/(j0.01) = -j100\,\Omega$ y el inductor $j20\,\Omega$; el paralelo es

$$
50 \parallel -j100 = \frac{-j5000}{50 - j100} = 40 - j20\,\Omega
$$

y $v_o$ sale del divisor de tensión:

$$
\mathbf{V}_o = 60\angle -90^\circ\,\frac{j20}{30 + (40 - j20) + j20}
$$

*Solución.*
La impedancia total es $70\,\Omega$, puramente resistiva: la reactancia del paralelo cancela la del inductor.

$$
\mathbf{V}_o = \frac{(60\angle -90^\circ)(20\angle 90^\circ)}{70} = 17.1429\angle 0^\circ\,\text{V},
\qquad
v_o(t) = 17.14\cos 200t\,\text{V}
$$

*Verificación.*
Balance de potencia media: la corriente es $60\angle -90^\circ/70 = 0.857143\angle -90^\circ\,\text{A}$; la fuente entrega $\tfrac{1}{2} \cdot 60 \cdot 0.857143 = 25.7143\,\text{W}$, y los resistores absorben $\tfrac{1}{2} \cdot 0.857143^2 \cdot 30 = 11.0204\,\text{W}$ y, con la tensión del paralelo $0.857143 \cdot 44.7214 = 38.3326\,\text{V}$, $38.3326^2/100 = 14.6939\,\text{W}$; en total $25.7143\,\text{W}$.
La netlist de la caja simula el circuito a 200 rad/s y da el mismo fasor.
