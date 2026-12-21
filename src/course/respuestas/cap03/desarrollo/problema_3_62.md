*Planteo.*
Los tres lazos giran en sentido horario: $i_1$ el de la fuente de 100 V y el resistor de 4 kΩ, $i_2$ el central con el de 8 kΩ, e $i_3$ el de la derecha con el de 2 kΩ y la fuente de 40 V.
Las dos fuentes de tensión tienen el terminal $+$ arriba.
Entre los lazos 1 y 2 está la fuente de 4 mA, que empuja hacia arriba; entre los lazos 2 y 3, la fuente dependiente $2i_1$, que empuja hacia abajo.
Cada fuente de corriente está en una rama compartida, así que los tres lazos forman un único superlazo.
Se trabaja en kΩ, mA y V.

*Ecuaciones.*
Por la rama de 4 mA suben $i_2 - i_1$, y por la de la fuente dependiente bajan $i_2 - i_3$:

$$
i_2 - i_1 = 4,
\qquad
i_2 - i_3 = 2 i_1
$$

LTK en el contorno exterior, que sube por la fuente de 100 V y baja por la de 40 V:

$$
-100 + 4 i_1 + 8 i_2 + 2 i_3 + 40 = 0
$$

*Solución.*
Las restricciones dan $i_2 = i_1 + 4$ e $i_3 = i_2 - 2i_1 = 4 - i_1$; en la LTK, $4 i_1 + 8 i_1 + 32 + 8 - 2 i_1 = 60$, es decir $10 i_1 = 20$:

$$
i_1 = 2\,\text{mA},
\qquad
i_2 = 6\,\text{mA},
\qquad
i_3 = 2\,\text{mA}
$$

*Verificación.*
Recorrido de las tensiones de los nodos superiores desde la fuente de 100 V: $100 - 4 \cdot 2 = 92\,\text{V}$, $92 - 8 \cdot 6 = 44\,\text{V}$ y $44 - 2 \cdot 2 = 40\,\text{V}$, que es la tensión de la fuente de la derecha.
Balance de potencia (V · mA = mW): la fuente de 100 V entrega $100 \cdot 2 = 200$ y la de 4 mA, que lleva su corriente de 0 a 92 V, $92 \cdot 4 = 368$.
La fuente dependiente lleva $2i_1 = 4\,\text{mA}$ de 44 V a 0 y absorbe $176$; la de 40 V recibe $i_3$ por su terminal $+$ y absorbe $80$; los resistores absorben $4 \cdot 2^2 + 8 \cdot 6^2 + 2 \cdot 2^2 = 312$.
Entregado: $568\,\text{mW}$; absorbido: $176 + 80 + 312 = 568\,\text{mW}$.
