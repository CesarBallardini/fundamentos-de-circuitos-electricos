*Planteo.*
En la figura 11.48, el puente tiene los nodos izquierdo $l$, superior $t$, derecho $r$ e inferior, que se toma como referencia.
Sus ramas son $-j10\,\Omega$ ($l$–$t$), 30 Ω ($t$–$r$), 40 Ω ($l$–referencia) y $j20\,\Omega$ ($r$–referencia); la fuente de $5\angle 90^\circ\,\text{A}$, con la flecha hacia arriba, va del nodo inferior al superior, y la carga $\mathbf{Z}_L$ ocupa la diagonal $l$–$r$.
Se piden la carga de máxima transferencia y la potencia máxima; los fasores son de pico.

*Tensión de Thevenin.*
Sin la carga, la corriente $j5\,\text{A}$ que entra en $t$ se reparte entre la rama izquierda ($-j10 + 40\,\Omega$) y la derecha ($30 + j20\,\Omega$):

$$
\mathbf{I}_1 = j5\,\frac{30 + j20}{70 + j10} = -1.1 + j2.3\,\text{A},
\qquad
\mathbf{I}_2 = j5\,\frac{40 - j10}{70 + j10} = 1.1 + j2.7\,\text{A}
$$

$$
\mathbf{V}_l = 40\,\mathbf{I}_1 = -44 + j92\,\text{V},
\qquad
\mathbf{V}_r = j20\,\mathbf{I}_2 = -54 + j22\,\text{V}
$$

$$
\mathbf{V}_{Th} = \mathbf{V}_l - \mathbf{V}_r = 10 + j70 = 70.7107\angle 81.8699^\circ\,\text{V}
$$

*Impedancia de Thevenin.*
Con la fuente de corriente abierta, entre $l$ y $r$ quedan en paralelo el camino por arriba ($-j10 + 30\,\Omega$) y el de abajo ($40 + j20\,\Omega$):

$$
\mathbf{Z}_{Th} = \frac{(30 - j10)(40 + j20)}{70 + j10} = \frac{1400 + j200}{70 + j10} = 20\,\Omega
$$

*Solución.*

$$
\mathbf{Z}_L = \mathbf{Z}_{Th}^* = 20\,\Omega
$$

$$
P_{máx} = \frac{|\mathbf{V}_{Th}|^2}{8R_{Th}} = \frac{70.7107^2}{8 \cdot 20} = \frac{5000}{160} = 31.25\,\text{W}
$$

*Verificación.*
Análisis nodal directo con los nodos $l$, $r$ y $t$ y la carga de 20 Ω conectada: da $\mathbf{V}_l - \mathbf{V}_r = 5 + j35\,\text{V}$, la mitad de $\mathbf{V}_{Th}$, como corresponde a una carga igual a $\mathbf{Z}_{Th}$ resistiva, y la carga absorbe $\tfrac{1}{2} \cdot 35.3553^2/20 = 31.25\,\text{W}$.
La netlist de la caja calcula $\mathbf{V}_{Th}$ y $\mathbf{Z}_{Th}$ con dos copias del puente.
