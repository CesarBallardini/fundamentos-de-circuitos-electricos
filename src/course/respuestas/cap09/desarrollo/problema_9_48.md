*Planteo.*
En la figura 9.55, la fuente $v_s$ alimenta el resistor de 10 Ω hasta un nodo $b$ del que bajan el inductor de 0.2 H y la rama del resistor de 30 Ω en serie con el capacitor de 0.5 mF; $i_x$ baja por esa rama.
Con $v_s = 20\operatorname{sen}(100t - 40^\circ)\,\text{V}$ se pide $i_x(t)$.

*Ecuaciones.*
En coseno, $20\operatorname{sen}(100t - 40^\circ) = 20\cos(100t - 130^\circ)$, así que $\mathbf{V}_s = 20\angle -130^\circ\,\text{V}$ con $\omega = 100\,\text{rad/s}$.
Las impedancias son $j\omega L = j20\,\Omega$ y $1/(j\omega C) = -j20\,\Omega$; la rama de $i_x$ vale $30 - j20\,\Omega$.
Un divisor de tensión da la tensión de $b$ y la ley de Ohm la corriente de la rama:

$$
\mathbf{Z}_p = j20 \parallel (30 - j20),
\qquad
\mathbf{V}_b = \mathbf{V}_s\,\frac{\mathbf{Z}_p}{10 + \mathbf{Z}_p},
\qquad
\mathbf{I}_x = \frac{\mathbf{V}_b}{30 - j20}
$$

*Solución.*

$$
\mathbf{Z}_p = \frac{j20\,(30 - j20)}{30} = 13.3333 + j20\,\Omega,
\qquad
\frac{\mathbf{Z}_p}{10 + \mathbf{Z}_p} = \frac{13.3333 + j20}{23.3333 + j20} = 0.782154\angle 15.7086^\circ
$$

$$
\mathbf{V}_b = (20\angle -130^\circ)(0.782154\angle 15.7086^\circ) = 15.6431\angle -114.291^\circ\,\text{V}
$$

$$
\mathbf{I}_x = \frac{15.6431\angle -114.291^\circ}{36.0555\angle -33.6901^\circ} = 0.433861\angle -80.6013^\circ\,\text{A},
\qquad
i_x(t) = 0.4339\cos(100t - 80.6^\circ)\,\text{A}
$$

*Verificación.*
Balance de potencia media.
La corriente de la fuente es $\mathbf{I} = \mathbf{V}_s/(10 + \mathbf{Z}_p) = 20\angle -130^\circ / 30.7318\angle 40.6013^\circ = 0.650791\angle -170.601^\circ\,\text{A}$, y la fuente entrega $\tfrac{1}{2} \cdot 20 \cdot 0.650791\cos 40.6013^\circ = 4.94118\,\text{W}$.
Los resistores absorben $\tfrac{1}{2} \cdot 10 \cdot 0.650791^2 + \tfrac{1}{2} \cdot 30 \cdot 0.433861^2 = 2.11765 + 2.82353 = 4.94118\,\text{W}$.
La netlist de la caja simula el circuito con la fuente en coseno a $-130^\circ$ y mide $i_x$ con una fuente de 0 V en serie con el capacitor: da el mismo fasor.
