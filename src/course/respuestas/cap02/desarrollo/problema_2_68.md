*Planteo.*
La fuente de 4 V alimenta, a través del resistor de 16 Ω, los resistores de 40 Ω y 60 Ω en paralelo; $I$ es la corriente que sale del terminal $+$.
En b) se intercala en serie con el de 16 Ω un amperímetro de 1 Ω de resistencia interna, que mide $I'$.
Se piden $I$, $I'$ y el error porcentual $|I - I'|/I \cdot 100$.

*Ecuaciones.*
Las dos mallas se reducen a una sola resistencia en serie con la fuente:

$$
I = \frac{4}{16 + 40 \parallel 60},
\qquad
I' = \frac{4}{16 + 1 + 40 \parallel 60}
$$

*Solución.*
$40 \parallel 60 = 2400/100 = 24\,\Omega$:

$$
I = \frac{4}{40} = 0.1\,\text{A},
\qquad
I' = \frac{4}{41} = 0.097561\,\text{A}
$$

$$
\text{error} = \frac{0.1 - 0.097561}{0.1} \cdot 100 = 2.439\,\%
$$

*Verificación.*
El error es la fracción de la resistencia total que agrega el medidor: $|I - I'|/I = 1 - 40/41 = 1/41 = 2.439\,\%$.
En a), balance de potencia: la fuente entrega $4 \cdot 0.1 = 0.4\,\text{W}$; el de 16 Ω absorbe $16 \cdot 0.01 = 0.16\,\text{W}$ y el paralelo, con $24 \cdot 0.1 = 2.4\,\text{V}$, $2.4^2/40 + 2.4^2/60 = 0.144 + 0.096 = 0.24\,\text{W}$: en total 0.4 W.
