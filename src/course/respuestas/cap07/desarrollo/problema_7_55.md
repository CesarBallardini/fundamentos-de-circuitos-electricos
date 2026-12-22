*Planteo.*
En la figura 7.121, el polo común de la llave está en el nodo $P$, del que bajan la fuente de tensión dependiente $4i_o$ ($+$ arriba) y sale el inductor de 0.5 H hacia el resistor de 2 Ω, con $v$ ($+$ arriba).
Un contacto lleva a la rama de 3 Ω y 24 V ($+$ arriba), con $i_o$ que sale de $P$ hacia la izquierda; el otro, a la rama de 8 Ω y 20 V ($+$ arriba).
Según la flecha y la nota, la llave pasa del contacto de 24 V al de 20 V en $t = 0$; se pide $v$ para $t < 0$ y $t > 0$.

*Ecuaciones.*
Para $t < 0$, la fuente dependiente fija $v_P = 4i_o$, y la rama de 3 Ω da $i_o = (v_P - 24)/3$:

$$
i_o = \frac{4i_o - 24}{3}
\quad\Rightarrow\quad
i_o = 24\,\text{A},
\qquad
v_P = 96\,\text{V}
$$

En cd el inductor es un cortocircuito, así que $v = v_P$ y la corriente del inductor es $96/2 = 48\,\text{A}$.
Para $t > 0$ la rama de 3 Ω queda abierta, $i_o = 0$ y la fuente dependiente vale 0 V: es un cortocircuito entre $P$ y la línea inferior.
La rama de 20 V queda en paralelo con ese cortocircuito y no influye en $v$; el inductor se descarga en el de 2 Ω, con $\tau = 0.5/2\,\text{s}$.

*Solución.*

$$
v = 96\,\text{V}\ (t < 0),
\qquad
\tau = 0.25\,\text{s},
\qquad
v(0^+) = 2 \cdot 48 = 96\,\text{V},
\qquad
v(\infty) = 0
$$

$$
v(t) = 96e^{-4t}\,\text{V}, \quad t > 0
$$

La corriente del inductor no salta, así que $v$ tampoco salta en $t = 0$.

*Verificación.*
Balance de energía para $t > 0$: el inductor guarda $\tfrac{1}{2} \cdot 0.5 \cdot 48^2 = 576\,\text{J}$, y el de 2 Ω disipa $\int_0^\infty 96^2e^{-8t}/2\,dt = 4608/8 = 576\,\text{J}$.
Para $t < 0$, la LTK por la rama de 3 Ω: $96 - 3 \cdot 24 = 24\,\text{V}$, la tensión de la fuente.
