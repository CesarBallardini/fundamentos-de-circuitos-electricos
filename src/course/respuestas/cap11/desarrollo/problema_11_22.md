*Planteo.*
La figura 11.53 muestra una senoide rectificada en onda completa: arcos de 0 a 4 A que se repiten cada $\pi\,\text{s}$, que se leen como $i(t) = |4\operatorname{sen} t|\,\text{A}$, con período $T = \pi\,\text{s}$.
Se pide su valor eficaz.

*Ecuaciones.*

$$
I_{rms}^2 = \frac{1}{T}\int_0^T i^2\,dt = \frac{1}{\pi}\int_0^\pi 16\operatorname{sen}^2 t\,dt
$$

Con $\operatorname{sen}^2 t = \tfrac{1}{2}(1 - \cos 2t)$, el término en $\cos 2t$ integra cero sobre $(0, \pi)$.

*Solución.*

$$
I_{rms}^2 = \frac{16}{\pi} \cdot \frac{\pi}{2} = 8,
\qquad
I_{rms} = \sqrt{8} = 2.82843\,\text{A}
$$

*Verificación.*
Elevar al cuadrado borra el signo, así que $i^2$ es el mismo que el de la senoide completa $4\operatorname{sen} t$, cuyo valor eficaz es $4/\sqrt{2} = 2.82843\,\text{A}$: la rectificación cambia el valor medio (de 0 a $8/\pi = 2.54648\,\text{A}$), no el eficaz.
La integración numérica de $i^2$ sobre un período da el mismo valor.
