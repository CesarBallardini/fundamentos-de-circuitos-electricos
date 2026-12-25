*Planteo.*
Un receptor de radio de 300 Ω de resistencia de entrada se conecta a una antena de 75 Ω de impedancia característica por medio de un transformador ideal de acoplamiento, con la antena en el primario y el receptor en el secundario (esquema propio).
Se pide la razón de vueltas que da la máxima potencia en el receptor.

*Ecuaciones.*
La potencia es máxima cuando el receptor, visto desde la antena, vale 75 Ω; con $n = N_2/N_1$, la definición del capítulo:

$$
\frac{300}{n^2} = 75
$$

*Solución.*

$$
n^2 = 4,
\qquad
n = 2
$$

Es un transformador 1:2, elevador visto desde la antena; expresada como $N_1/N_2$, la relación es 0.5.

*Verificación.*
El receptor reflejado vale $300/2^2 = 75\,\Omega$, la impedancia de la antena.
Conectado directamente, el receptor recibiría $V_s^2 \cdot 300/375^2$, el 64 % del máximo $V_s^2/(4 \cdot 75)$: $4 \cdot 75 \cdot 300/375^2 = 0.64$.
La respuesta impresa en el apéndice G, 0.5, es la relación $N_1/N_2$.
