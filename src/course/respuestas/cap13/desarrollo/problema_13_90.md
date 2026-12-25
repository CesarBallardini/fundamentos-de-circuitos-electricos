*Planteo.*
Un transformador de 4 kVA y 2400/240 V eficaces tiene, según el enunciado, 250 vueltas en el secundario.
Errata del enunciado: da 250 vueltas en el secundario y pide las del secundario; la respuesta toma las 250 vueltas como dato del secundario y da también la lectura con 250 vueltas en el primario.
Se piden a) la razón de vueltas, b) el número de vueltas y c) las corrientes nominales de los dos lados.

*Ecuaciones.*
La razón de vueltas es la de tensiones; las vueltas de un lado salen de las del otro, y las corrientes nominales, de la potencia sobre cada tensión:

$$
n = \frac{V_2}{V_1},
\qquad
N_1 = \frac{N_2}{n},
\qquad
I_1 = \frac{S}{V_1},
\qquad
I_2 = \frac{S}{V_2}
$$

*Solución.*
a)

$$
n = \frac{240}{2400} = 0.1
$$

b) Con $N_2 = 250$ vueltas,

$$
N_1 = \frac{250}{0.1} = 2500\,\text{vueltas}
$$

Si las 250 vueltas son las del primario, el secundario tiene $0.1 \cdot 250 = 25$ vueltas.

c)

$$
I_1 = \frac{4000}{2400} = 1.66667\,\text{A},
\qquad
I_2 = \frac{4000}{240} = 16.6667\,\text{A}
$$

Las corrientes no dependen de cuál de las dos lecturas se tome.

*Verificación.*
$N_2/N_1 = 250/2500 = 0.1$ y $I_1/I_2 = 1.66667/16.6667 = 0.1 = n$, y $V_1 I_1 = V_2 I_2 = 4\,\text{kVA}$.
