*Planteo.*
La fuente de 2 A sube hasta el nodo $T$, del que baja el resistor de 4 Ω, con $i_o$ hacia abajo, hasta la línea inferior, que es el terminal $b$.
De $T$ sale la fuente dependiente $10i_o$, con el $+$ en $T$, seguida del resistor de 2 Ω hasta el terminal $a$.
Hay una fuente dependiente, así que $R_N$ se obtiene como $V_{Th}/I_N$ y se comprueba con una fuente de prueba.

*Ecuaciones.*
A circuito abierto no circula corriente por el resistor de 2 Ω, y los 2 A bajan todos por el de 4 Ω:

$$
i_o = 2\,\text{A},
\qquad
V_{Th} = v_a = 4 i_o - 10 i_o = -6 i_o
$$

Con $a$ unido a $b$, la corriente de cortocircuito $I_N$ sale de $T$ por la fuente dependiente y el resistor de 2 Ω; la LCK en $T$ y la LTK por esa rama son

$$
2 = i_o + I_N,
\qquad
4 i_o - 10 i_o - 2 I_N = 0
$$

*Solución.*
A circuito abierto, $V_{Th} = -12\,\text{V}$.
En cortocircuito, la LTK da $I_N = -3 i_o$, y la LCK $2 = -2 i_o$: $i_o = -1\,\text{A}$ e

$$
I_N = 3\,\text{A},
\qquad
R_N = \frac{V_{Th}}{I_N} = \frac{-12}{3} = -4\,\Omega
$$

La resistencia negativa es posible porque la fuente dependiente entrega potencia: no hay ningún resistor de $-4\,\Omega$, sino un circuito que, visto desde $a$-$b$, responde así.

*Verificación.*
Con la fuente de 2 A abierta se inyecta 1 A de prueba en $a$: recorre el resistor de 2 Ω y la fuente dependiente hasta $T$ y baja por el de 4 Ω, así que $i_o = 1\,\text{A}$ y $v_T = 4\,\text{V}$.
Entonces $v_a = v_T - 10 i_o + 2 \cdot 1 = 4 - 10 + 2 = -4\,\text{V}$, y la resistencia vista es $-4/1 = -4\,\Omega$.
