*Planteo.*
Se toma como referencia el conductor inferior y se llama $A$ al nodo al que llega el resistor de 5 Ω: es todo el conductor vertical de la izquierda de la red, del que baja el de 15 Ω y salen hacia la derecha los de 60 Ω, 12 Ω y 6 Ω.
Los de 12 Ω y 6 Ω terminan en un mismo conductor vertical, el nodo $B$, del que bajan el de 20 Ω y, en diagonal, el de 80 Ω hasta la esquina inferior derecha, que es la referencia.
El de 60 Ω llega a la esquina superior derecha, unida por un conductor con la referencia: va de $A$ a la referencia.
$R_\text{eq}$ es la resistencia que ve la fuente de 40 V, e $i_o$ su corriente.

*Ecuaciones.*

$$
R_\text{eq} = 5 + 15 \parallel 60 \parallel \bigl(6 \parallel 12 + 20 \parallel 80\bigr),
\qquad
i_o = \frac{40}{R_\text{eq}}
$$

*Solución.*
$6 \parallel 12 = 4\,\Omega$ y $20 \parallel 80 = 16\,\Omega$, en serie $20\,\Omega$; $15 \parallel 60 = 12\,\Omega$, y $12 \parallel 20 = 7.5\,\Omega$:

$$
R_\text{eq} = 5 + 7.5 = 12.5\,\Omega,
\qquad
i_o = \frac{40}{12.5} = 3.2\,\text{A}
$$

*Verificación.*
La tensión de $A$ es $40 - 5 \cdot 3.2 = 24\,\text{V}$; por el de 15 Ω bajan 1.6 A, por el de 60 Ω 0.4 A y por la rama de 20 Ω equivalentes 1.2 A, que suman los 3.2 A de $i_o$.
Balance de potencia: la fuente entrega $40 \cdot 3.2 = 128\,\text{W}$; el de 5 Ω absorbe $5 \cdot 3.2^2 = 51.2\,\text{W}$ y el resto de la red $24^2/7.5 = 76.8\,\text{W}$: en total, 128 W.
