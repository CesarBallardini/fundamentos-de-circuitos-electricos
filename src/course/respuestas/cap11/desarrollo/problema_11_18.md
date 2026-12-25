*Planteo.*
En la figura 11.49, el conductor superior es el nodo $t$, la unión de la izquierda el nodo $m$, el centro el nodo $c$, la unión de la derecha el nodo $r$, y el conductor inferior la referencia.
La fuente de $60\angle 0^\circ\,\text{V}$ tiene el $-$ en $t$ y el $+$ en $c$; la de $5\angle 0^\circ\,\text{A}$, con la flecha hacia arriba, inyecta en $c$.
Las demás ramas son 40 Ω ($t$–$m$), $j20\,\Omega$ ($m$–referencia), 40 Ω ($m$–$c$), 80 Ω ($c$–$r$) y $-j10\,\Omega$ ($t$–$r$); la carga $\mathbf{Z}_L$ va de $r$ a la referencia.
Como indica la nota, el cruce central de la rama de las fuentes con la de 40 Ω y 80 Ω es un nodo.
Se pide la carga de máxima transferencia; los fasores son de pico.

*Tensión de Thevenin.*
Con $\mathbf{V}_c = \mathbf{V}_t + 60$, las incógnitas son $\mathbf{V}_t$, $\mathbf{V}_m$ y $\mathbf{V}_r$; las LCK en $m$, en $r$ (sin la carga) y en el supernodo $t$–$c$ son

$$
\frac{\mathbf{V}_m - \mathbf{V}_t}{40} + \frac{\mathbf{V}_m - \mathbf{V}_c}{40} + \frac{\mathbf{V}_m}{j20} = 0,
\qquad
\frac{\mathbf{V}_r - \mathbf{V}_c}{80} + \frac{\mathbf{V}_r - \mathbf{V}_t}{-j10} = 0
$$

$$
\frac{\mathbf{V}_t - \mathbf{V}_m}{40} + \frac{\mathbf{V}_t - \mathbf{V}_r}{-j10} + \frac{\mathbf{V}_c - \mathbf{V}_m}{40} + \frac{\mathbf{V}_c - \mathbf{V}_r}{80} = 5
$$

$$
\begin{bmatrix} -0.05 & 0.05 - j0.05 & 0 \\ -0.0125 - j0.1 & 0 & 0.0125 + j0.1 \\ 0.0625 + j0.1 & -0.05 & -0.0125 - j0.1 \end{bmatrix}
\begin{bmatrix} \mathbf{V}_t \\ \mathbf{V}_m \\ \mathbf{V}_r \end{bmatrix}
=
\begin{bmatrix} 1.5 \\ 0.75 \\ 2.75 \end{bmatrix}
$$

El sistema da $\mathbf{V}_t = 70 + j100\,\text{V}$, $\mathbf{V}_m = j100\,\text{V}$ y $\mathbf{V}_{Th} = \mathbf{V}_r = 70.9231 + j92.6154 = 116.652\angle 52.5558^\circ\,\text{V}$.

*Impedancia de Thevenin.*
Con la fuente de tensión en cortocircuito, $t$ y $c$ son un mismo nodo; con la de corriente abierta, desde $r$ se ve $-j10 \parallel 80$ hasta ese nodo, de él los dos resistores de 40 Ω en paralelo hasta $m$, y de $m$ la reactancia de $j20\,\Omega$ hasta la referencia, todo en serie:

$$
\mathbf{Z}_{Th} = (1.23077 - j9.84615) + 20 + j20 = 21.2308 + j10.1538\,\Omega
$$

*Solución.*

$$
\mathbf{Z}_L = \mathbf{Z}_{Th}^* = 21.2308 - j10.1538\,\Omega
$$

con la que la carga recibe $P_{máx} = |\mathbf{V}_{Th}|^2/(8R_{Th}) = 116.652^2/(8 \cdot 21.2308) = 80.1178\,\text{W}$.

*Verificación.*
Análisis nodal directo con $\mathbf{Z}_L$ conectada (se suma $1/\mathbf{Z}_L$ al coeficiente de $\mathbf{V}_r$ en la LCK de $r$): da $\mathbf{V}_r = 57.6087 + j29.3478\,\text{V}$, y la carga absorbe $\tfrac{1}{2}|\mathbf{V}_r|^2\operatorname{Re}(1/\mathbf{Z}_L) = 80.1178\,\text{W}$.
La netlist de la caja calcula $\mathbf{V}_{Th}$ y $\mathbf{Z}_{Th}$ con dos copias del circuito y da los mismos valores.
