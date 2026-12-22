*Planteo.*
En la figura 7.147, el generador de 120 V ($+$ arriba) alimenta, a través del interruptor del circuito, el motor, en paralelo con el resistor de descarga de 400 Ω.
La bobina del motor se modela como 50 H en serie con 100 Ω.
El sistema está en estado estable cuando se abre el interruptor, en $t = 0$; se pide la corriente del resistor de descarga 100 ms después.

*Ecuaciones.*
Antes, en cd, la inductancia es un cortocircuito y la bobina lleva

$$
i(0) = \frac{120}{100} = 1.2\,\text{A}
$$

mientras el de 400 Ω lleva $120/400 = 0.3\,\text{A}$, hacia abajo.
Después, el generador queda desconectado y la corriente de la bobina, que no salta, circula por el lazo de la bobina y el de 400 Ω:

$$
\tau = \frac{L}{R} = \frac{50}{100 + 400},
\qquad
i(t) = 1.2e^{-t/\tau}
$$

*Solución.*

$$
\tau = 0.1\,\text{s},
\qquad
i(0.1) = 1.2e^{-1} = 0.44146\,\text{A}
$$

Es el módulo de la corriente del resistor de descarga: ahora sube por él, en sentido contrario a los 0.3 A que lo recorrían con el generador conectado.

*Verificación.*
Balance de energía: la inductancia guarda $\tfrac{1}{2} \cdot 50 \cdot 1.2^2 = 36\,\text{J}$, y las dos resistencias disipan $\int_0^\infty 500 \cdot 1.44e^{-20t}\,dt = 720/20 = 36\,\text{J}$.
La simulación de la netlist de la caja (el interruptor se abre en 1 ns) da $0.441455\,\text{A}$ en $t = 0.1\,\text{s}$ y una constante de tiempo de $0.1\,\text{s}$.
