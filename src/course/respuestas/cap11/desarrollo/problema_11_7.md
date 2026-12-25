*Planteo.*
En la figura 11.39, a la izquierda, la fuente de $8\angle 20^\circ\,\text{V}$ ($+$ arriba) se une por el resistor de 4 Ω, con $\mathbf{I}_o$ hacia la derecha, al $+$ de la fuente de tensión controlada $0.1\mathbf{V}_o$, cuyo $-$ está en la referencia.
A la derecha, sobre el nodo superior $c$, están la fuente de corriente controlada $8\mathbf{I}_o$ (flecha hacia abajo, de $c$ a la referencia) y la reactancia de $j5\,\Omega$; de $c$, la reactancia de $-j5\,\Omega$ lleva al nodo $d$, del que baja el resistor de 10 Ω con $\mathbf{V}_o$ ($+$ arriba).
Se pide la potencia promedio del resistor de 10 Ω; los fasores son de pico.

*Ecuaciones.*
La malla de la izquierda da $\mathbf{I}_o = (8\angle 20^\circ - 0.1\mathbf{V}_o)/4$, así que $8\mathbf{I}_o = 2(8\angle 20^\circ) - 0.2\mathbf{V}_o$.
Las LCK en $c$ y en $d$ son

$$
\frac{\mathbf{V}_c}{j5} + \frac{\mathbf{V}_c - \mathbf{V}_o}{-j5} + 8\mathbf{I}_o = 0,
\qquad
\frac{\mathbf{V}_c - \mathbf{V}_o}{-j5} = \frac{\mathbf{V}_o}{10}
$$

En la primera, los términos de $\mathbf{V}_c$ se anulan, porque $1/(j5) + 1/(-j5) = 0$, y queda

$$
-j0.2\,\mathbf{V}_o - 0.2\,\mathbf{V}_o + 16\angle 20^\circ = 0
$$

*Solución.*

$$
\mathbf{V}_o = \frac{16\angle 20^\circ}{0.2 + j0.2} = 56.5685\angle -25^\circ\,\text{V}
$$

$$
P_{10\,\Omega} = \tfrac{1}{2}\,\frac{|\mathbf{V}_o|^2}{10} = \tfrac{1}{2} \cdot \frac{56.5685^2}{10} = 160\,\text{W}
$$

*Verificación.*
Balance de potencia compleja, con $\mathbf{I}_o = 1.41421\angle 65^\circ\,\text{A}$ y, de la LCK en $d$, $\mathbf{V}_c = \mathbf{V}_o(1 - j0.5) = 63.2456\angle -51.5651^\circ\,\text{V}$.
La fuente independiente entrega $\tfrac{1}{2}(8\angle 20^\circ)\mathbf{I}_o^* = 4 - j4\,\text{VA}$; la controlada $0.1\mathbf{V}_o$ absorbe $\tfrac{1}{2}(0.1\mathbf{V}_o)\mathbf{I}_o^* = -j4\,\text{VA}$ (entrega $j4$), y la $8\mathbf{I}_o$ absorbe $\tfrac{1}{2}\mathbf{V}_c(8\mathbf{I}_o)^* = -160 - j320\,\text{VA}$ (entrega $160 + j320$).
En total se entregan $164 + j320\,\text{VA}$: los resistores toman $\tfrac{1}{2} \cdot 1.41421^2 \cdot 4 + 160 = 164\,\text{W}$ y las reactancias, con $|\mathbf{V}_c|^2/(2 \cdot 5) = 400\,\text{VAR}$ en $j5\,\Omega$ y $-\tfrac{1}{2} \cdot 5.65685^2 \cdot 5 = -80\,\text{VAR}$ en $-j5\,\Omega$, $320\,\text{VAR}$.
La netlist de la caja simula el circuito a $\omega = 1\,\text{rad/s}$ y da la misma potencia.
