*Planteo.*
En la figura 11.75, la fuente de corriente $2\angle 30^\circ\,\text{A}$ (flecha hacia arriba) inyecta su corriente en el nodo superior izquierdo; de ese nodo baja el resistor de 5 Ω y sale la serie de 3 Ω y $j4\,\Omega$ hacia el nodo de la derecha, del que bajan el capacitor de $-j2\,\Omega$ y el resistor de 6 Ω.
Se pide la potencia compleja que entrega la fuente.
El fasor sin rótulo se toma eficaz, como hace el libro desde la sección 11.4: $\mathbf{S} = I_{rms}^2\,\mathbf{Z}$; con el fasor de pico la potencia es la mitad.

*Ecuaciones.*
La impedancia que ve la fuente es

$$
\mathbf{Z} = 5 \parallel \left[3 + j4 + (-j2 \parallel 6)\right],
\qquad
\mathbf{S} = I_{rms}^2\,\mathbf{Z} = \mathbf{V}_a\mathbf{I}_s^*
$$

*Solución.*
$-j2 \parallel 6 = 0.6 - j1.8\,\Omega$, así que la rama de la derecha vale $3.6 + j2.2\,\Omega$ y

$$
\mathbf{Z} = \frac{5(3.6 + j2.2)}{8.6 + j2.2} = 2.27157 + j0.69797 = 2.37639\angle 17.0802^\circ\,\Omega
$$

$$
\mathbf{S} = 2^2 \cdot 2.37639\angle 17.0802^\circ = 9.50554\angle 17.0802^\circ = 9.08629 + j2.79188\,\text{VA}
$$

*Verificación.*
Conservación de la potencia compleja.
La tensión de la fuente es $\mathbf{V}_a = \mathbf{I}_s\mathbf{Z} = 4.75277\angle 47.0802^\circ\,\text{V}$; por el 5 Ω pasan $0.950554\,\text{A}$, por la serie $3 + j4\,\Omega$ pasan $1.12651\angle 15.6507^\circ\,\text{A}$, y el nodo de la derecha queda en $2.13741\angle -55.9144^\circ\,\text{V}$.
Los resistores absorben $4.51777 + 3.80711 + 0.761421 = 9.08629\,\text{W}$ (5 Ω, 3 Ω y 6 Ω).
El inductor absorbe $1.12651^2 \cdot 4 = 5.07614\,\text{VAR}$ y el capacitor $-2.13741^2/2 = -2.28426\,\text{VAR}$: suman $2.79188\,\text{VAR}$.
La netlist de la caja simula el circuito y da la misma potencia compleja.
