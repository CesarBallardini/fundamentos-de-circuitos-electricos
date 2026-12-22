*Planteo.*
En la figura 6.65, la fuente de 15 V ($+$ arriba) alimenta, por el capacitor de 5 F, el terminal $a$; entre $a$ y $b$ están el de 3 F y el de 2 F en paralelo, y $b$ es la línea inferior.
Se pide el equivalente de Thevenin en $a$-$b$, con los capacitores inicialmente descargados (condición para que el equivalente exista).

*Ecuaciones.*
En vacío, el de 5 F y el grupo de $3 + 2 = 5\,\text{F}$ forman un divisor capacitivo (problema 6.25); con la fuente anulada (en cortocircuito), el de 5 F queda en paralelo con el grupo:

$$
V_{Th} = \frac{5}{5 + 5} \cdot 15,
\qquad
C_{Th} = 5 + 3 + 2
$$

*Solución.*

$$
V_{Th} = 7.5\,\text{V}, \qquad C_{Th} = 10\,\text{F}
$$

El equivalente es la fuente de 7.5 V en serie con un capacitor de 10 F.

*Verificación.*
Con un capacitor de carga $C_x$ entre $a$ y $b$, el circuito original da $v_{ab} = 15 \cdot 5/(5 + 5 + C_x)$ y el equivalente $7.5 \cdot 10/(10 + C_x)$; las dos expresiones valen $75/(10 + C_x)$ (por ejemplo, 3.75 V con $C_x = 10\,\text{F}$).
