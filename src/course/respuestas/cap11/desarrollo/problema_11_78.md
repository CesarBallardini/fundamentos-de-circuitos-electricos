*Planteo.*
En la figura 11.93, la fuente $20\cos 4t\,\text{V}$ ($+$ arriba) alimenta, por el resistor de 10 Ω, la bobina de corriente del wattímetro, que entra por su marca $\pm$ y sale al nodo $c$.
De $c$, el resistor de 5 Ω y el inductor de 1 H en serie llegan al nodo $e$, del que bajan el resistor de 4 Ω y el capacitor de $\tfrac{1}{12}\,\text{F}$; la bobina de tensión mide $c$ respecto de la referencia, con su $\pm$ en $c$.
Se pide la lectura, $P = \operatorname{Re}(\mathbf{V}_c\mathbf{I}^*)$; con fasores eficaces, $\mathbf{V}_s = 20/\sqrt{2} = 14.1421\angle 0^\circ\,\text{V}$.

*Ecuaciones.*
A $\omega = 4\,\text{rad/s}$: $j\omega L = j4\,\Omega$ y $1/(j\omega C) = -j3\,\Omega$.
El wattímetro mide la potencia de todo lo que está a la derecha de $c$:

$$
\mathbf{Z}_r = 5 + j4 + 4 \parallel (-j3),
\qquad
\mathbf{I} = \frac{\mathbf{V}_s}{10 + \mathbf{Z}_r},
\qquad
P = I_{rms}^2\operatorname{Re}(\mathbf{Z}_r)
$$

*Solución.*
$4 \parallel (-j3) = 1.44 - j1.92\,\Omega$, así que $\mathbf{Z}_r = 6.44 + j2.08\,\Omega$ y la impedancia total es $16.44 + j2.08 = 16.5711\angle 7.21079^\circ\,\Omega$:

$$
\mathbf{I} = \frac{14.1421}{16.5711\angle 7.21079^\circ} = 0.853424\angle -7.21079^\circ\,\text{A},
\qquad
P = 0.853424^2 \cdot 6.44 = 4.69046\,\text{W}
$$

*Verificación.*
Por elementos: el resistor de 5 Ω disipa $0.853424^2 \cdot 5 = 3.64166\,\text{W}$; la tensión de $e$ es $\mathbf{I}(1.44 - j1.92) = 2.04822\angle -60.3409^\circ\,\text{V}$, y el resistor de 4 Ω disipa $2.04822^2/4 = 1.0488\,\text{W}$; la suma es $4.69046\,\text{W}$.
También $\operatorname{Re}(\mathbf{V}_c\mathbf{I}^*)$ con $\mathbf{V}_c = \mathbf{I}\mathbf{Z}_r = 5.7756\angle 10.6887^\circ\,\text{V}$ da $5.7756 \cdot 0.853424\cos 17.8995^\circ = 4.69046\,\text{W}$.
La netlist de la caja simula el circuito con la bobina de corriente como fuente de 0 V y da la misma lectura.
