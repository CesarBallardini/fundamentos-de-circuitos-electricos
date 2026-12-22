*Planteo.*
En la figura 7.118, la fuente de 20 V ($+$ arriba) y el resistor de 10 Ω llegan al nodo $a$; de $a$ bajan la rama de la llave en serie con el resistor de 40 Ω y el inductor de 5 H, con $i$ hacia abajo.
Según la flecha, la llave se cierra en $t = 0$ y agrega la rama de 40 Ω.
Se pide $i(t)$ para $t > 0$.

*Ecuaciones.*
En cd el inductor es un cortocircuito, así que $v_a = 0$ antes y después de la maniobra.
Antes, $i(0) = 20/10\,\text{A}$.
Después, la rama de 40 Ω queda en paralelo con el cortocircuito del inductor y no lleva corriente: $i(\infty) = 20/10\,\text{A}$.
Con la fuente apagada, el inductor ve $10 \parallel 40 = 8\,\Omega$, y $\tau = 5/8\,\text{s}$.

*Solución.*

$$
i(0) = i(\infty) = 2\,\text{A},
\qquad
\tau = 0.625\,\text{s}
$$

Como el valor inicial y el final coinciden, el término $[i(0) - i(\infty)]e^{-t/\tau}$ es nulo y no hay transitorio:

$$
i(t) = 2\,\text{A}, \quad t > 0
$$

*Verificación.*
La solución constante cumple todas las ecuaciones después de cerrar la llave: con $di/dt = 0$ la tensión del inductor es nula, $v_a = 0$, por el de 40 Ω no circula corriente, y la LTK por la fuente da $20 = 10 \cdot 2$.
