*Planteo.*
Un amplificador estereofónico de impedancia de salida 7.2 kΩ se acopla a un altavoz de 8 Ω con un transformador ideal de 3000 vueltas en el primario (esquema propio).
Se pide el número de vueltas del secundario.

*Ecuaciones.*
El acoplamiento de impedancias exige que el altavoz, visto desde el primario, valga la impedancia de salida del amplificador; con $n = N_2/N_1$:

$$
\frac{8}{n^2} = 7200,
\qquad
N_2 = n\,N_1
$$

*Solución.*

$$
n^2 = \frac{8}{7200} = \frac{1}{900},
\qquad
n = \frac{1}{30},
\qquad
N_2 = \frac{3000}{30} = 100\,\text{vueltas}
$$

*Verificación.*
Con 3000 y 100 vueltas, el altavoz se ve desde el primario como $8 \cdot (3000/100)^2 = 8 \cdot 900 = 7200\,\Omega$, la impedancia del amplificador.
Con esa razón el amplificador entrega al altavoz la máxima potencia, $V_s^2/(4 \cdot 7200)$; conectado directamente, el altavoz recibiría $V_s^2 \cdot 8/7208^2$, apenas el 0.44 % de ese máximo.
