*Planteo.*
En la figura 8.118 *a*), el circuito original tiene tres mallas: la izquierda con la fuente de 9 V ($+$ arriba), el resistor de 2 Ω y el de 6 Ω; la central con el de 6 Ω, el de 4 Ω y el de 1 Ω; la derecha con el de 1 Ω y la fuente de 3 A (flecha hacia arriba).
Sobre él está dibujado el dual, que la parte *b*) redibuja: la fuente de 9 A entra en el nodo 1, ½ Ω va de 1 a la referencia, ⅙ Ω de 1 a 2, ¼ Ω de 2 a la referencia, 1 Ω de 2 a 3, y la fuente de 3 V tiene el $-$ en 3 y el $+$ en la referencia.
El enunciado no formula una pregunta: se comprueba que *b*) es el dual de *a*) y se resuelven los dos.

*Ecuaciones.*
La construcción pone un nodo del dual dentro de cada malla (1, 2 y 3, de izquierda a derecha) y la referencia afuera; cada elemento compartido por dos mallas une sus nodos, con su dual: $R \to 1/R$, una fuente de tensión que sube en el sentido horario de la malla pasa a ser una fuente de corriente que entra en su nodo, y una fuente de corriente pasa a ser una fuente de tensión.
Las corrientes de malla del original, en sentido horario, cumplen (la fuente de 3 A va contra el sentido horario de su malla)

$$
2i_1 + 6(i_1 - i_2) = 9,
\qquad
6(i_2 - i_1) + 4i_2 + 1(i_2 - i_3) = 0,
\qquad
i_3 = -3
$$

y las tensiones de nodo del dual cumplen

$$
\frac{v_1}{1/2} + \frac{v_1 - v_2}{1/6} = 9,
\qquad
\frac{v_2 - v_1}{1/6} + \frac{v_2}{1/4} + \frac{v_2 - v_3}{1} = 0,
\qquad
v_3 = -3
$$

que son las mismas ecuaciones con $v_k$ en lugar de $i_k$: *b*) es el dual de *a*).

*Solución.*
Las dos primeras quedan $8x_1 - 6x_2 = 9$ y $-6x_1 + 11x_2 = -3$, con determinante $88 - 36 = 52$:

$$
x_1 = \frac{9 \cdot 11 - 6 \cdot 3}{52} = 1.557692,
\qquad
x_2 = \frac{8 \cdot (-3) + 6 \cdot 9}{52} = 0.576923,
\qquad
x_3 = -3
$$

donde $x_k$ vale $v_k$ en volts en el dual e $i_k$ en amperes en el original.

*Verificación.*
Balance de potencia en el dual: la fuente de 9 A entrega $9 \cdot 1.557692 = 14.019231\,\text{W}$ y la de 3 V, recorrida de $-$ a $+$ por $(v_2 - v_3)/1 = 3.576923\,\text{A}$, entrega $10.730769\,\text{W}$; los resistores absorben $4.852811 + 5.771450 + 1.331361 + 12.794379 = 24.75\,\text{W}$, la suma.
