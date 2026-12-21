*Planteo.*
El circuito tiene cinco lazos, todos en sentido horario: $i_1$ e $i_2$ arriba, a la izquierda y a la derecha; $i_3$, $i_4$ e $i_5$ abajo, de izquierda a derecha.
Arriba, cada lazo tiene un resistor de 10 Ω; las ramas verticales superiores son 8 Ω con 12 V (izquierda), 4 Ω con 24 V (centro, compartida por $i_1$ e $i_2$) y 8 Ω con 40 V (derecha).
La fila media tiene 6 Ω y 2 Ω bajo $i_1$, y 2 Ω y 6 Ω bajo $i_2$; abajo, las ramas verticales son 8 Ω con 30 V, 4 Ω, 4 Ω y 8 Ω con 32 V.
Todas las fuentes tienen el terminal $+$ arriba: un lazo que sube por una fuente gana su tensión y uno que baja la pierde.

*Ecuaciones.*
LTK por inspección, con las resistencias en Ω y las tensiones en V.
En el lazo 1, por ejemplo, la suma es $8 + 10 + 4 + 6 + 2 = 30\,\Omega$; sube por la fuente de 12 V y baja por la de 24 V, así que el segundo miembro es $12 - 24 = -12$.
En el lazo 2, sube por la de 24 V y baja por la de 40 V: $24 - 40 = -16$.

$$
\begin{aligned}
30 i_1 - 4 i_2 - 6 i_3 - 2 i_4 &= -12 \\
-4 i_1 + 30 i_2 - 2 i_4 - 6 i_5 &= -16 \\
-6 i_1 + 18 i_3 - 4 i_4 &= 30 \\
-2 i_1 - 2 i_2 - 4 i_3 + 12 i_4 - 4 i_5 &= 0 \\
-6 i_2 - 4 i_4 + 18 i_5 &= -32
\end{aligned}
$$

El lazo 3 sube por la fuente de 30 V y el lazo 5 baja por la de 32 V; el lazo 4 no tiene fuentes.

*Solución.*
El sistema 5×5 da, en amperes:

$$
i_1 = -0.2779,
\quad
i_2 = -1.049,
\quad
i_3 = 1.468,
\quad
i_4 = -0.4761,
\quad
i_5 = -2.233
$$

*Verificación.*
Balance de potencia, con la corriente que sube por cada fuente: la de 12 V entrega $12 i_1 = -3.34\,\text{W}$; la de 24 V, $24 (i_2 - i_1) = -18.50\,\text{W}$; la de 40 V, $40 (-i_2) = 41.95\,\text{W}$; la de 30 V, $30 i_3 = 44.05\,\text{W}$; y la de 32 V, $32 (-i_5) = 71.46\,\text{W}$.
En total entregan $135.62\,\text{W}$, que es la potencia de los resistores, $\mathbf{i}^{\mathsf T} \mathbf{R}\, \mathbf{i} = 135.62\,\text{W}$, con la matriz de las ecuaciones.
Las fuentes de 12 V y de 24 V resultan absorber potencia: sus corrientes entran por el terminal $+$.
