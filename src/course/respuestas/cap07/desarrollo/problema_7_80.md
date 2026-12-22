*Planteo.*
En la figura 7.144, la fuente de 30 V ($+$ arriba) alimenta por el resistor de 10 Ω el nodo izquierdo $l$, del que baja el resistor de 5 Ω con $i_1$ hacia abajo.
El polo común de la llave está en el nodo derecho $r$, del que bajan el resistor de 6 Ω, con $i_2$, y el inductor de 4 H, con $i_L$ hacia abajo y $v_o$ ($+$ arriba).
El contacto $a$ une $r$ con $l$; el contacto $b$ lleva al resistor de 3 Ω, que baja a la línea inferior.
La llave estuvo en $a$ mucho tiempo y pasa a $b$ en $t = 0$; se pide a) $i_1$, $i_2$ y $v_o$ en $t = 0$, b) $i_L(t)$ y c) los valores finales.

*Ecuaciones.*
Antes, en cd, el inductor une $l$ y $r$ con la línea inferior: pone en cortocircuito al de 5 Ω y al de 6 Ω, y toma toda la corriente de la fuente:

$$
v_o(0^-) = 0,
\qquad
i_1(0^-) = i_2(0^-) = 0,
\qquad
i_L(0) = \frac{30}{10}
$$

Después, el circuito se divide en dos partes.
A la izquierda quedan la fuente, el de 10 Ω y el de 5 Ω: $i_1 = 30/(10 + 5)$ desde $t = 0^+$.
A la derecha, el inductor se descarga en el de 6 Ω en paralelo con el de 3 Ω:

$$
R_{Th} = 6 \parallel 3 = 2\,\Omega,
\qquad
\tau = \frac{4}{2},
\qquad
v_o = -2i_L,
\qquad
i_2 = \frac{v_o}{6}
$$

*Solución.*
a) El enunciado no aclara si pide los valores inmediatamente antes o después de la maniobra; se dan los dos.
Antes: $i_1(0^-) = 0$, $i_2(0^-) = 0$, $v_o(0^-) = 0$.
Después, con $i_L(0^+) = 3\,\text{A}$:

$$
i_1(0^+) = 2\,\text{A},
\qquad
v_o(0^+) = -2 \cdot 3 = -6\,\text{V},
\qquad
i_2(0^+) = -1\,\text{A}
$$

b)

$$
\tau = 2\,\text{s},
\qquad
i_L(t) = 3e^{-t/2}\,\text{A}, \quad t > 0
$$

c) $i_1(\infty) = 2\,\text{A}$, $i_2(\infty) = 0$ y $v_o(\infty) = 0$.

*Verificación.*
La simulación de la netlist de la caja (dos interruptores complementarios que conmutan en $t = 1\,\text{ns}$) da $i_1(0^+) = 2.0\,\text{A}$, $i_2(0^+) = -1.0\,\text{A}$, $v_o(0^+) = -6.0\,\text{V}$, $i_L(0.5) = 2.33640\,\text{A}$, $i_L(2) = 1.10364\,\text{A}$, $\tau = 2.0\,\text{s}$ e $i_1(10) = 2.0\,\text{A}$; la expresión de b) da $3e^{-0.25} = 2.336402\,\text{A}$ y $3e^{-1} = 1.103638\,\text{A}$.
Balance de energía: el inductor guarda $\tfrac{1}{2} \cdot 4 \cdot 3^2 = 18\,\text{J}$, y los 2 Ω disipan $\int_0^\infty 2 \cdot 9e^{-t}\,dt = 18\,\text{J}$.
