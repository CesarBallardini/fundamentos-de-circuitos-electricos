*Planteo.*
El amplificador se representa, como en el esquema del bloque, por una fuente $v_s$ en serie con su resistencia interna $R_i = 9\,\Omega$; el altavoz es la carga $R_L$, conectada entre los terminales de salida.
Se pide el valor de $R_L$ que recibe la mayor potencia para una $v_s$ dada.
Es un problema de diseño: la respuesta es un valor de resistencia, no una tensión ni una corriente del circuito.

*Ecuaciones.*
La corriente del lazo es $i = v_s/(9 + R_L)$, y la potencia en el altavoz,

$$
p(R_L) = R_L\, i^2 = \frac{v_s^2\, R_L}{(9 + R_L)^2}
$$

*Solución.*
La derivada respecto de $R_L$ es

$$
\frac{dp}{dR_L} = v_s^2\, \frac{(9 + R_L)^2 - 2 R_L (9 + R_L)}{(9 + R_L)^4} = v_s^2\, \frac{9 - R_L}{(9 + R_L)^3}
$$

Es positiva para $R_L < 9\,\Omega$ y negativa para $R_L > 9\,\Omega$, así que la potencia es máxima en

$$
R_L = 9\,\Omega
$$

y vale $p_{\max} = v_s^2 \cdot 9/18^2 = v_s^2/36$.
Es el caso particular de la condición $R_L = R_{\text{Th}}$ de máxima transferencia de potencia, que se demuestra en el capítulo 4.

*Verificación.*
Con $v_s = 1\,\text{V}$: $p(4.5) = 4.5/13.5^2 = 0.02469\,\text{W}$, $p(9) = 9/18^2 = 0.02778\,\text{W}$ y $p(18) = 18/27^2 = 0.02469\,\text{W}$.
En general, $p(R_L) = p(81/R_L)$, porque $\dfrac{81/R_L}{(9 + 81/R_L)^2} = \dfrac{81 R_L}{(9 R_L + 81)^2} = \dfrac{R_L}{(R_L + 9)^2}$: cada valor de potencia menor que el máximo se alcanza con dos resistencias de producto 81, y el máximo está donde las dos coinciden, $R_L = \sqrt{81} = 9\,\Omega$.
