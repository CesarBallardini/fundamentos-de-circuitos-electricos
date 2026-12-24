*Planteo.*
En la figura 10.130 hay dos partes unidas por la referencia y por fuentes controladas.
A la izquierda, la fuente de $6\cos 4t\,\text{V}$ ($+$ arriba), el resistor de 4 Ω y el capacitor de 20 mF en serie llegan al $+$ de la fuente controlada $0.5v_o$, con $i_o$ bajando por ella.
A la derecha, la fuente controlada $4i_o$ saca corriente del nodo $B$ hacia la referencia (flecha hacia abajo); de $B$ bajan el resistor de 10 Ω y sale el inductor de 2 H hasta el nodo $C$, del que baja el capacitor de 25 mF con $v_o$ ($+$ arriba).
Se piden $v_o$ e $i_o$ con el simulador.

*Ecuaciones.*
A $\omega = 4\,\text{rad/s}$: la rama serie vale $\mathbf{Z}_s = 4 + 1/(j4 \cdot 0.02) = 4 - j12.5\,\Omega$, el inductor $j8\,\Omega$ y el capacitor $1/(j4 \cdot 0.025) = -j10\,\Omega$.
En la netlist, la fuente $0.5v_o$ es un elemento E controlado por $\mathbf{V}_C$, y la $4i_o$ un elemento F controlado por la corriente de una fuente de 0 V en serie con la primera.
Las incógnitas $\mathbf{V}_B$, $\mathbf{V}_C = \mathbf{V}_o$ e $\mathbf{I}_o$ cumplen la LCK en $B$ y en $C$ y la LTK de la malla izquierda:

$$
\frac{\mathbf{V}_B}{10} + \frac{\mathbf{V}_B - \mathbf{V}_o}{j8} + 4\mathbf{I}_o = 0,
\qquad
\frac{\mathbf{V}_B - \mathbf{V}_o}{j8} = \frac{\mathbf{V}_o}{-j10},
\qquad
\mathbf{I}_o = \frac{6 - 0.5\mathbf{V}_o}{4 - j12.5}
$$

*Solución.*
La segunda da $\mathbf{V}_B = \mathbf{V}_o(1 + j8/(-j10)) = 0.2\,\mathbf{V}_o$; con eso la primera da $\mathbf{I}_o$ en función de $\mathbf{V}_o$, y la tercera cierra el sistema:

$$
\mathbf{V}_o = 34.1112 + j7.63683 = 34.9556\angle 12.6193^\circ\,\text{V},
\qquad
\mathbf{I}_o = 0.0203649 - j0.890963 = 0.891196\angle -88.6906^\circ\,\text{A}
$$

$$
v_o(t) = 34.96\cos(4t + 12.62^\circ)\,\text{V},
\qquad
i_o(t) = 0.8912\cos(4t - 88.69^\circ)\,\text{A}
$$

*Verificación.*
Balance de potencia compleja: la fuente independiente entrega $\tfrac{1}{2} \cdot 6\,\mathbf{I}_o^* = 0.0610946 + j2.67289\,\text{VA}$; la fuente $0.5v_o$, que recibe $\mathbf{I}_o$ por su $+$, entrega $-\tfrac{1}{2}(0.5\mathbf{V}_o)\mathbf{I}_o^* = 1.52737 - j7.63683\,\text{VA}$, y la $4i_o$, $-\tfrac{1}{2}\mathbf{V}_B(4\mathbf{I}_o)^* = 2.44378 - j12.2189\,\text{VA}$; en total, $4.03224 - j17.1829\,\text{VA}$.
Los resistores disipan $\tfrac{1}{2}(4|\mathbf{I}_o|^2 + |\mathbf{V}_B|^2/10) = 4.03224\,\text{W}$, y los dos capacitores y el inductor absorben $-17.1829\,\text{var}$.
La netlist de la caja da los dos fasores.
