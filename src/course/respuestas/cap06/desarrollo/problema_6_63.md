*Planteo.*
En la figura 6.85, las fuentes $i_1(t)$ e $i_2(t)$ (flechas hacia arriba) alimentan juntas el reactor de 2 H, con $v_o$ ($+$ arriba).
$i_1$ es un triángulo: sube de 0 a 3 A entre 0 y 3 s y baja a 0 en 6 s.
$i_2$ sube de 0 a 4 A entre 0 y 2 s, cae de golpe a 0, vale 0 hasta 4 s, salta a 4 A y baja a 0 en 6 s.
Se pide $v_o(t)$.

*Ecuaciones.*
Por la LCK el reactor lleva $i_1 + i_2$ hacia abajo, y con la convención pasiva

$$
v_o = 2\,\frac{d(i_1 + i_2)}{dt}
$$

Un salto $\Delta i$ en la corriente da un impulso de área $L\,\Delta i$.

*Solución.*
Pendientes: $i_1$ tiene $+1\,\text{A/s}$ en $0 < t < 3$ y $-1\,\text{A/s}$ en $3 < t < 6$; $i_2$ tiene $+2\,\text{A/s}$ en $0 < t < 2$, 0 en $2 < t < 4$ y $-2\,\text{A/s}$ en $4 < t < 6$.

| Tramo (s) | $d(i_1 + i_2)/dt$ (A/s) | $v_o$ (V) |
|:--|--:|--:|
| 0 a 2 | 3 | 6 |
| 2 a 3 | 1 | 2 |
| 3 a 4 | −1 | −2 |
| 4 a 6 | −3 | −6 |

En $t = 2\,\text{s}$ la corriente cae 4 A: impulso de $2 \cdot (-4) = -8\,\text{V·s}$; en $t = 4\,\text{s}$ sube 4 A: impulso de $+8\,\text{V·s}$.

*Verificación.*
La integral de $v_o$ entre 0 y 3 s, con el impulso, es $6 \cdot 2 + 2 \cdot 1 - 8 = 6\,\text{V·s}$, y $6/2 = 3\,\text{A}$ es la corriente total en 3 s ($i_1 = 3$, $i_2 = 0$).
Entre 0 y 6 s el área es $12 + 2 - 2 - 12 - 8 + 8 = 0$: la corriente vuelve a 0, como $i_1$ e $i_2$ en $t = 6\,\text{s}$.
