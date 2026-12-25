*Planteo.*
En la figura 11.52, la fuente de $120\angle 60^\circ\,\text{V}$ ($+$ arriba) llega por el resistor de 100 Ω al nodo $m$, del que baja la rama de 40 Ω en serie con $j30\,\Omega$.
De $m$, la reactancia de $-j10\,\Omega$ lleva al nodo $a$, del que bajan el resistor de 50 Ω y la fuente de $2\angle 90^\circ\,\text{A}$ (flecha hacia arriba, inyecta en $a$); el terminal $b$ es el conductor inferior.
Se pide la carga puramente resistiva que recibe la máxima potencia entre $a$ y $b$; los fasores son de pico.

*Ecuaciones.*
A la izquierda de $m$, la fuente con el resistor de 100 Ω y la rama $40 + j30\,\Omega$ se reemplazan por su equivalente de Thevenin:

$$
\mathbf{V}_m' = 120\angle 60^\circ\,\frac{40 + j30}{140 + j30} = 41.9058\angle 84.7751^\circ\,\text{V},
\qquad
\mathbf{Z}_m = 100 \parallel (40 + j30) = 31.7073 + j14.6341\,\Omega
$$

En serie con $-j10\,\Omega$ queda $\mathbf{Z}_s = 31.7073 + j4.63415\,\Omega$, en paralelo con el resistor de 50 Ω entre $a$ y $b$.

*Solución.*
Con las dos fuentes anuladas:

$$
\mathbf{Z}_{Th} = \mathbf{Z}_s \parallel 50 = 19.5011 + j1.72979 = 19.5777\angle 5.06899^\circ\,\Omega
$$

Para una carga resistiva, la potencia es máxima en

$$
R = |\mathbf{Z}_{Th}| = 19.5777\,\Omega
$$

Por superposición, $\mathbf{V}_{Th} = \mathbf{V}_m' \cdot 50/(\mathbf{Z}_s + 50) + j2\,\mathbf{Z}_{Th} = 0.311924 + j64.3256 = 64.3263\angle 89.7222^\circ\,\text{V}$, y la carga recibe

$$
P_{máx} = \tfrac{1}{2}\left|\frac{\mathbf{V}_{Th}}{\mathbf{Z}_{Th} + R}\right|^2 R = \tfrac{1}{2} \cdot 1.64446^2 \cdot 19.5777 = 26.4714\,\text{W}
$$

*Verificación.*
Análisis nodal directo en $m$ y $a$: sin carga da $\mathbf{V}_a = 0.311924 + j64.3256\,\text{V}$, el mismo $\mathbf{V}_{Th}$; con $R = 19.5777\,\Omega$ conectada, $\mathbf{V}_a = 32.1947\angle 87.1877^\circ\,\text{V}$, y $\tfrac{1}{2}|\mathbf{V}_a|^2/R = 26.4714\,\text{W}$.
La netlist de la caja calcula $\mathbf{V}_{Th}$ y $\mathbf{Z}_{Th}$ con dos copias del circuito y da los mismos valores.
