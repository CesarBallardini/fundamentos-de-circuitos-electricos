*Planteo.*
La fuente de 10 V alimenta una escalera: el resistor de 3 Ω en serie, el de 4 Ω vertical, el de 2 Ω en serie, el de 6 Ω vertical y, cerrando la escalera, el de 1 Ω en serie con el de 2 Ω.
$I$ es la corriente de la fuente y $R_\text{eq}$ la resistencia que ve.
Se reduce desde el extremo derecho.

*Ecuaciones.*

$$
R_\text{eq} = 3 + 4 \parallel \bigl[2 + 6 \parallel (1 + 2)\bigr],
\qquad
I = \frac{10}{R_\text{eq}}
$$

*Solución.*
$6 \parallel 3 = 2\,\Omega$; con el de 2 Ω en serie, $4\,\Omega$; $4 \parallel 4 = 2\,\Omega$:

$$
R_\text{eq} = 3 + 2 = 5\,\Omega,
\qquad
I = \frac{10}{5} = 2\,\text{A}
$$

*Verificación.*
El primer nodo queda a $10 - 3 \cdot 2 = 4\,\text{V}$: por el de 4 Ω bajan 1 A y por el de 2 Ω en serie pasa 1 A, así que el segundo nodo queda a $4 - 2 \cdot 1 = 2\,\text{V}$.
Por el de 6 Ω bajan $1/3\,\text{A}$ y por la rama de 1 Ω y 2 Ω $2/3\,\text{A}$, que suman 1 A.
Balance de potencia: la fuente entrega $10 \cdot 2 = 20\,\text{W}$; los resistores absorben $3 \cdot 2^2 + 4 \cdot 1^2 + 2 \cdot 1^2 + 6 \cdot (1/3)^2 + 3 \cdot (2/3)^2 = 12 + 4 + 2 + 0.6667 + 1.3333 = 20\,\text{W}$.
