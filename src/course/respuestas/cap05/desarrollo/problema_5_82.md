*Planteo.*
Un convertidor digital-analógico (CDA) de cinco bits cubre de 0 a 7.75 V.
Se pide cuánta tensión aporta cada bit; no hay un circuito con valores, sólo el rango y el número de bits.

*Ecuaciones.*
En un CDA de pesos binarios la salida es un múltiplo del escalón del bit menos significativo (LSB); con cinco bits, la palabra máxima, 11111, vale $2^5 - 1 = 31$ escalones:

$$
31 \cdot V_{\text{LSB}} = 7.75\,\text{V}
$$

Cada bit pesa el doble que el siguiente: el bit $k$, contado desde el LSB ($k = 0, \ldots, 4$), vale $2^k\,V_{\text{LSB}}$.

*Solución.*

$$
V_{\text{LSB}} = \frac{7.75}{31} = 0.25\,\text{V}
$$

Del bit más significativo (MSB) al menos significativo, los pesos son 4, 2, 1, 0.5 y 0.25 V.

*Verificación.*
La suma de los cinco pesos, $4 + 2 + 1 + 0.5 + 0.25 = 7.75\,\text{V}$, es el extremo del rango, y la palabra 00000 da 0 V.
Entre dos palabras consecutivas la salida cambia en 0.25 V: por ejemplo, 01111 da 3.75 V y 10000 da 4 V.
