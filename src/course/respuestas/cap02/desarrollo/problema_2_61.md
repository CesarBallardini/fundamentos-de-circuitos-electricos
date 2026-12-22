*Planteo.*
La fuente de alimentación entrega 70 W a dos bombillas $R_x$ y $R_y$ en paralelo; $I$ es la corriente que sale de su terminal $+$.
Las bombillas se eligen entre $R_1 = 80\,\Omega$ (0.60 USD), $R_2 = 90\,\Omega$ (0.90 USD) y $R_3 = 100\,\Omega$ (0.75 USD), y se pide el par más barato con $I$ dentro de $1.2\,\text{A} \pm 5\,\%$, es decir entre 1.14 A y 1.26 A.
Como en la nota, la fuente se toma como de potencia fija, 70 W.

*Ecuaciones.*
Con la resistencia del paralelo $R = R_x \parallel R_y$, la potencia de la fuente fija la corriente:

$$
70 = I^2 R
\quad\Rightarrow\quad
I = \sqrt{\frac{70}{R}}
$$

La condición sobre $I$ equivale a $70/1.26^2 \le R \le 70/1.14^2$, es decir $44.09\,\Omega \le R \le 53.86\,\Omega$.

*Solución.*
Los seis pares posibles (se puede repetir un tipo):

| Par | $R$ [Ω] | $I$ [A] | Costo [USD] | Cumple |
|:--|--:|--:|--:|:--|
| $R_1$ y $R_1$ | 40.000 | 1.3229 | 1.20 | no |
| $R_1$ y $R_2$ | 42.353 | 1.2856 | 1.50 | no |
| $R_1$ y $R_3$ | 44.444 | 1.2550 | 1.35 | sí |
| $R_2$ y $R_2$ | 45.000 | 1.2472 | 1.80 | sí |
| $R_2$ y $R_3$ | 47.368 | 1.2156 | 1.65 | sí |
| $R_3$ y $R_3$ | 50.000 | 1.1832 | 1.50 | sí |

El par más barato que cumple es $R_1$ y $R_3$: $I = \sqrt{70/44.444} = 1.255\,\text{A}$ por 1.35 USD.
La elección incluye la bombilla de tamaño no estándar; el par más barato de todos, dos $R_1$, deja la corriente fuera de la tolerancia.

*Verificación.*
Con $R_1 \parallel R_3 = 80 \cdot 100/180 = 44.444\,\Omega$ y $I = 1.255\,\text{A}$, la fuente tiene $v = 44.444 \cdot 1.255 = 55.78\,\text{V}$ y entrega $55.78 \cdot 1.255 = 70\,\text{W}$.
Las bombillas llevan $55.78/80 = 0.6972\,\text{A}$ y $55.78/100 = 0.5578\,\text{A}$, que suman 1.255 A; el apartamiento respecto de 1.2 A es $0.055/1.2 = 4.6\,\%$, dentro del 5 %.
