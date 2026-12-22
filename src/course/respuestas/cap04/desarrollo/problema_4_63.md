*Planteo.*
El resistor de 20 Ω, con $v_o$ ($+$ arriba), baja desde el nodo superior izquierdo $T$ hasta la línea inferior; de $T$ sale el resistor de 10 Ω hacia el terminal superior $a$.
La fuente dependiente $0.5v_o$ sube desde la línea inferior, que es el terminal $b$, hasta $a$; $v_o = v_T$.
No hay fuentes independientes, así que $I_N = 0$; $R_N$ se obtiene con una fuente de tensión de prueba $v$ entre $a$ y $b$.

*Ecuaciones.*
Con $v_a = v$, los resistores de 10 Ω y 20 Ω forman un divisor de tensión, y la corriente $i$ que entrega la fuente de prueba es la del resistor de 10 Ω menos la que aporta la fuente dependiente:

$$
v_o = v\,\frac{20}{10 + 20},
\qquad
i = \frac{v - v_o}{10} - 0.5v_o
$$

*Solución.*
$v_o = 2v/3$ e

$$
i = \frac{v}{30} - \frac{v}{3} = -0.3\,v,
\qquad
R_N = \frac{v}{i} = -\frac{10}{3} = -3.3333\,\Omega
$$

$R_N$ es negativa: la fuente dependiente entrega más corriente de la que absorben los resistores.

*Verificación.*
Con 1 A de prueba inyectado en $a$, la LCK en $T$, $(v_a - v_T)/10 = v_T/20$, da $v_a = 1.5\,v_T$, y la LCK en $a$, $1 + 0.5v_T = v_T/20$, da $v_T = -2.2222\,\text{V}$.
Entonces $v_a = -3.3333\,\text{V}$ y la resistencia vista es $-3.3333/1 = -3.3333\,\Omega$.
