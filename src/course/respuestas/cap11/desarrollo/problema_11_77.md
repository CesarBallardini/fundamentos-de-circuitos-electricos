*Planteo.*
En la figura 11.92, la fuente $120\cos 2t\,\text{V}$ ($+$ arriba) alimenta, por el resistor de 6 Ω y el inductor de 4 H en serie, la bobina de corriente del wattímetro, que entra por su marca $\pm$ y sale al nodo $c$, del que bajan el capacitor de 0.1 F y el resistor de 15 Ω.
La bobina de tensión mide $c$ respecto de la referencia, con su $\pm$ en $c$.
Se pide la lectura, $P = \operatorname{Re}(\mathbf{V}_c\mathbf{I}^*)$; con fasores eficaces, $\mathbf{V}_s = 120/\sqrt{2} = 84.8528\angle 0^\circ\,\text{V}$.

*Ecuaciones.*
A $\omega = 2\,\text{rad/s}$: $j\omega L = j8\,\Omega$ y $1/(j\omega C) = -j5\,\Omega$.
Las bobinas del wattímetro ideal no cambian el circuito: la corriente medida es la de la serie, y la tensión la de $\mathbf{Z}_p = 15 \parallel (-j5)$.

$$
\mathbf{I} = \frac{\mathbf{V}_s}{6 + j8 + \mathbf{Z}_p},
\qquad
\mathbf{V}_c = \mathbf{I}\,\mathbf{Z}_p,
\qquad
P = \operatorname{Re}(\mathbf{V}_c\mathbf{I}^*) = I_{rms}^2\operatorname{Re}(\mathbf{Z}_p)
$$

*Solución.*
$\mathbf{Z}_p = 15(-j5)/(15 - j5) = 1.5 - j4.5\,\Omega$ y la impedancia total es $7.5 + j3.5 = 8.27647\angle 25.0169^\circ\,\Omega$:

$$
\mathbf{I} = \frac{84.8528}{8.27647\angle 25.0169^\circ} = 10.2523\angle -25.0169^\circ\,\text{A},
\qquad
\mathbf{V}_c = 48.6309\angle -96.5819^\circ\,\text{V}
$$

$$
P = 10.2523^2 \cdot 1.5 = 157.664\,\text{W}
$$

*Verificación.*
El wattímetro mide la potencia del paralelo, y en él sólo disipa el resistor: $V_{c,rms}^2/15 = 48.6309^2/15 = 157.664\,\text{W}$, el mismo valor.
Con amplitudes de pico el resultado es igual: $\tfrac{1}{2} \cdot 68.7745^2/15 = 157.664\,\text{W}$, con $|\mathbf{V}_c| = 68.7745\,\text{V}$ de pico.
La netlist de la caja simula el circuito con la bobina de corriente como fuente de 0 V y da la misma lectura.
