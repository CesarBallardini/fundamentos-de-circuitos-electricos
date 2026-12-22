*Planteo.*
El sacapuntas, de 240 mW a 6 V, se conecta a la batería de 9 V a través del interruptor y del resistor $R_x$, todos en serie.
Se pide $R_x$ para que el sacapuntas reciba su tensión nominal con el interruptor cerrado.

*Ecuaciones.*
La corriente de la serie es la nominal del sacapuntas, y $R_x$ tiene que tomar la tensión que sobra:

$$
i = \frac{p}{v} = \frac{0.240}{6},
\qquad
R_x = \frac{9 - 6}{i}
$$

*Solución.*

$$
i = 0.04\,\text{A} = 40\,\text{mA},
\qquad
R_x = \frac{3}{0.04} = 75\,\Omega
$$

*Verificación.*
El sacapuntas equivale a $6/0.04 = 150\,\Omega$, y el divisor de tensión da $9 \cdot 150/(75 + 150) = 6\,\text{V}$ sobre él.
Balance de potencia: la batería entrega $9 \cdot 0.04 = 0.36\,\text{W}$; $R_x$ absorbe $75 \cdot 0.04^2 = 0.12\,\text{W}$ y el sacapuntas 0.24 W.
