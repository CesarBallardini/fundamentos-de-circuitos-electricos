*Planteo.*
La fuente de 20 V (con el $+$ arriba) alimenta, por el resistor de 3 Ω, el nodo $m$.
El resistor variable $R$ va de $m$ al nodo $n$; en paralelo con él, la rama superior tiene el resistor de 2 Ω y la fuente de 10 V, con el $+$ del lado de $n$.
De $n$ bajan el resistor de 5 Ω y la fuente de 6 A, que saca su corriente de $n$ hacia la línea inferior, que es la referencia.
Se retira $R$ y se calcula el equivalente de Thevenin entre $m$ y $n$; la potencia máxima se da con $R = R_{Th}$ y vale $V_{Th}^2/(4R_{Th})$.

*Ecuaciones.*
Sin $R$, la fuente de 20 V, el resistor de 3 Ω, el de 2 Ω y la fuente de 10 V forman una sola rama hasta $n$; con $i$ en esa rama, de $m$ hacia $n$:

$$
v_m = 20 - 3i,
\qquad
v_n = v_m - 2i + 10,
\qquad
i = \frac{v_n}{5} + 6
$$

Con las fuentes apagadas, entre $m$ y $n$ se ve el resistor de 2 Ω en paralelo con el camino $3 + 5$ por la línea inferior:

$$
R_{Th} = 2 \parallel (3 + 5)
$$

*Solución.*
$v_n = 30 - 5i$, y la LCK en $n$ da $i = 6 - i + 6$: $i = 6\,\text{A}$, $v_m = 2\,\text{V}$ y $v_n = 0$.

$$
V_{Th} = v_m - v_n = 2\,\text{V},
\qquad
R = R_{Th} = \frac{2 \cdot 8}{10} = 1.6\,\Omega,
\qquad
p_{\text{máx}} = \frac{2^2}{4 \cdot 1.6} = 0.625\,\text{W}
$$

*Verificación.*
Análisis nodal con $R = 1.6\,\Omega$ conectado: la LCK en $m$ y en $n$,

$$
\frac{20 - v_m}{3} = \frac{v_m - v_n}{1.6} + \frac{v_m - v_n + 10}{2},
\qquad
\frac{v_m - v_n}{1.6} + \frac{v_m - v_n + 10}{2} = \frac{v_n}{5} + 6
$$

da $v_m = 1.625\,\text{V}$ y $v_n = 0.625\,\text{V}$: sobre $R$ hay 1 V, la mitad de $V_{Th}$, y absorbe $1^2/1.6 = 0.625\,\text{W}$.
