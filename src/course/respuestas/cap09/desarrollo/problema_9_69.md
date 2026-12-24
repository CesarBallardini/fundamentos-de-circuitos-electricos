*Planteo.*
La figura 9.76 da cada elemento por su admitancia: desde el terminal de arriba, 2 S en serie hasta un nodo $a$ del que baja $j5\,\text{S}$; de $a$ salen en serie 1 S y $-j3\,\text{S}$ hasta un nodo $b$ del que baja $j1\,\text{S}$; de $b$ sale $-j2\,\text{S}$ en serie con 4 S, que baja al terminal de abajo.
Se pide la admitancia equivalente $\mathbf{Y}_{\text{eq}}$.

*Ecuaciones.*
Con admitancias las reglas se invierten: en paralelo se suman, y en serie se combinan como resistencias en paralelo,

$$
\mathbf{Y}_{\text{serie}} = \frac{1}{\dfrac{1}{\mathbf{Y}_1} + \dfrac{1}{\mathbf{Y}_2} + \cdots}
$$

La escalera se reduce desde el extremo lejano hacia los terminales.

*Solución.*
La rama del extremo, $-j2\,\text{S}$ en serie con 4 S, más $j1\,\text{S}$ en paralelo, da la admitancia vista desde $b$:

$$
\frac{(-j2)(4)}{4 - j2} = 0.8 - j1.6\,\text{S},
\qquad
\mathbf{Y}_b = j1 + 0.8 - j1.6 = 0.8 - j0.6\,\text{S}
$$

Luego 1 S, $-j3\,\text{S}$ e $\mathbf{Y}_b$ en serie, más $j5\,\text{S}$ en paralelo:

$$
\frac{1}{1 + \dfrac{1}{-j3} + \dfrac{1}{0.8 - j0.6}} = \frac{1}{1 + j0.333333 + 0.8 + j0.6} = \frac{1}{1.8 + j0.933333} = 0.437838 - j0.227027\,\text{S}
$$

$$
\mathbf{Y}_a = j5 + 0.437838 - j0.227027 = 0.437838 + j4.77297\,\text{S}
$$

Por último, 2 S en serie con $\mathbf{Y}_a$:

$$
\mathbf{Y}_{\text{eq}} = \frac{1}{0.5 + \dfrac{1}{\mathbf{Y}_a}} = \frac{1}{0.5 + 0.0190588 - j0.207765} = \frac{1}{0.519059 - j0.207765} = 1.66052 + j0.664659 = 1.78860\angle 21.8148^\circ\,\text{S}
$$

*Verificación.*
Con impedancias, cada admitancia $y$ pasa a $1/y$: $2\,\text{S} \to 0.5\,\Omega$, $j5\,\text{S} \to -j0.2\,\Omega$, $1\,\text{S} \to 1\,\Omega$, $-j3\,\text{S} \to j0.333333\,\Omega$, $j1\,\text{S} \to -j1\,\Omega$, $-j2\,\text{S} \to j0.5\,\Omega$ y $4\,\text{S} \to 0.25\,\Omega$.
La reducción serie-paralelo habitual da $\mathbf{Z}_{\text{eq}} = 0.519059 - j0.207765\,\Omega$, cuya inversa es la misma $\mathbf{Y}_{\text{eq}}$.
La netlist de la caja simula esas impedancias a 1 rad/s con una fuente de prueba de 1 A y da la misma admitancia.
