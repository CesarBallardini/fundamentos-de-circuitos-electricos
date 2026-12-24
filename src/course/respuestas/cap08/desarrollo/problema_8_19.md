*Planteo.*
En la figura 8.73, la fuente de 120 V, el resistor de 10 Ω y la llave llegan al nodo $m$; de $m$ baja el inductor de 4 H a la línea inferior, y de $m$ sube el capacitor de 1 F (tensión $v$, $+$ arriba), cuyo terminal $+$ vuelve por el cable de la derecha a la línea inferior.
Así el capacitor queda entre $m$ ($-$) y la referencia ($+$).
La llave se abre en $t = 0$ (la flecha se aleja del contacto); se pide $v(t)$ para $t > 0$.

*Ecuaciones.*
Para $t < 0$, en cd, el inductor pone $m$ en la referencia: $v = 0$, y la corriente de la fuente baja por el inductor:

$$
v(0^-) = 0,
\qquad
i_L(0^-) = \frac{120}{10} = 12\,\text{A}
$$

Para $t > 0$ queda un lazo $LC$ sin resistencia: $i_L$ baja por el inductor, vuelve por el cable de la derecha y entra al capacitor por su terminal $+$, de modo que

$$
1 \cdot \frac{dv}{dt} = i_L,
\qquad
4\,\frac{di_L}{dt} = v_m = -v
$$

$$
\alpha = 0,
\qquad
\omega_0 = \frac{1}{\sqrt{4 \cdot 1}} = 0.5\,\text{rad/s}
$$

*Solución.*
Valores iniciales: $v(0^+) = 0$ y $dv/dt(0^+) = 12\,\text{V/s}$; sin resistencia la respuesta no se amortigua y no tiende a un valor final.
Con $v = A\cos 0.5t + B\sin 0.5t$, $A = 0$ y $0.5B = 12$:

$$
v(t) = 24\sin 0.5t\,\text{V}, \quad t > 0
$$

*Verificación.*
Con $i_L = dv/dt = 12\cos 0.5t$, $4\,di_L/dt = -24\sin 0.5t = -v$: se cumple la LTK del lazo.
Conservación de la energía: los $\tfrac{1}{2} \cdot 4 \cdot 12^2 = 288\,\text{J}$ del inductor pasan enteros al capacitor en el pico, $\tfrac{1}{2} \cdot 1 \cdot 24^2 = 288\,\text{J}$.
La simulación de la netlist de la caja da $\omega_0 = 0.5\,\text{rad/s}$.
