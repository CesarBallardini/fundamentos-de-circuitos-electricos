*Planteo.*
En la figura 14.97, entre los bornes $a$ y $b$ está el capacitor de 0.5 F (con la corriente $\mathbf{I}_x$ hacia abajo); la bobina de 1 H va de $a$ al nodo $c$, y de $c$ a $b$ bajan el resistor de 2 Ω y la fuente de corriente controlada $0.5\mathbf{I}_x$, que entrega su corriente hacia $c$.
Se piden a) el circuito escalado con $K_m = 200$ y $K_f = 10^4$ y b) su impedancia de Thevenin en $a$-$b$ en $\omega = 10^4\,\text{rad/s}$.

*Ecuaciones.*
a) El escalamiento:

$$
R' = K_mR,
\qquad
L' = \frac{K_m}{K_f}L,
\qquad
C' = \frac{C}{K_mK_f}
$$

La ganancia $0.5$ de la fuente controlada relaciona dos corrientes, no tiene unidad y no cambia.

b) Con una fuente de prueba de 1 A que entra por $a$, $\mathbf{Z}_{Th} = \mathbf{V}_a$; el nodo $b$ es la referencia.
LCK en $a$ y en $c$, con $\mathbf{I}_x = j\omega C'\mathbf{V}_a$:

$$
j\omega C'\mathbf{V}_a + \frac{\mathbf{V}_a - \mathbf{V}_c}{j\omega L'} = 1,
\qquad
\frac{\mathbf{V}_c - \mathbf{V}_a}{j\omega L'} + \frac{\mathbf{V}_c}{R'} = 0.5\,\mathbf{I}_x
$$

*Solución.*
a)

$$
R' = 200 \cdot 2 = 400\,\Omega,
\qquad
L' = \frac{200}{10^4} \cdot 1 = 20\,\text{mH},
\qquad
C' = \frac{0.5}{200 \cdot 10^4} = 0.25\,\mu\text{F}
$$

b) En $\omega = 10^4\,\text{rad/s}$, $j\omega L' = j200\,\Omega$ y $1/(j\omega C') = -j400\,\Omega$.
Resolviendo las dos ecuaciones,

$$
\mathbf{Z}_{Th} = \mathbf{V}_a = 600 - j200\,\Omega = 632.456\angle{-18.4349^\circ}\,\Omega
$$

*Verificación.*
Por otro camino, el circuito original en $\omega = 1\,\text{rad/s}$: la corriente de la bobina es $1 - \mathbf{I}_x$, en $c$ la del resistor es $1 - \mathbf{I}_x + 0.5\mathbf{I}_x$, así que $\mathbf{V}_c = 2 - \mathbf{I}_x$ y $\mathbf{V}_a = \mathbf{V}_c + j(1 - \mathbf{I}_x)$; con $\mathbf{I}_x = j0.5\,\mathbf{V}_a$, $\mathbf{V}_a = (2 + j)/(0.5 + j0.5) = 3 - j\,\Omega$.
El escalamiento multiplica las impedancias por $K_m$ en $\omega' = K_f\omega$: $200(3 - j) = 600 - j200\,\Omega$, el resultado de b).
La netlist de la caja simula el circuito escalado en $10^4\,\text{rad/s}$ y da la misma $\mathbf{Z}_{Th}$.
