*Planteo.*
El filtro de la figura 14.90 b), el pasaaltas de $C$ en serie y $R$ a tierra con un seguidor, tiene su corte de 3 dB en $f_c = 1\,\text{kHz}$; no se dan $R$ ni $C$.
Su entrada es una senoide de 120 mV de frecuencia variable; se pide la amplitud de la salida en a) 200 Hz, b) 2 kHz y c) 10 kHz.

*Ecuaciones.*
Del problema 14.61, $\mathbf{H}(j\omega) = j\omega RC/(1 + j\omega RC)$ con $f_c = 1/(2\pi RC)$; en función de $x = f/f_c$,

$$
|\mathbf{H}| = \frac{x}{\sqrt{1 + x^2}},
\qquad
|\mathbf{V}_o| = 120\,\text{mV} \cdot |\mathbf{H}|
$$

*Solución.*
a) $x = 0.2$: $|\mathbf{H}| = 0.2/\sqrt{1.04} = 0.196116$ y $|\mathbf{V}_o| = 23.5339\,\text{mV}$.

b) $x = 2$: $|\mathbf{H}| = 2/\sqrt{5} = 0.894427$ y $|\mathbf{V}_o| = 107.331\,\text{mV}$.

c) $x = 10$: $|\mathbf{H}| = 10/\sqrt{101} = 0.995037$ y $|\mathbf{V}_o| = 119.404\,\text{mV}$.

*Verificación.*
Con datos supuestos, $R = 10\,\text{k}\Omega$ y $C = 1/(2\pi \cdot 1000 \cdot 10^4) = 15.9155\,\text{nF}$ (corte en 1 kHz), la función del circuito evaluada en $s = j2\pi \cdot 2000$ da $|sRC/(1 + sRC)| = 0.894427$, el valor de b).
Caso límite: muy por encima del corte la salida tiende a los 120 mV de la entrada, y c), una década arriba, ya está a 0.5 % de ese valor.
Por debajo del corte, la asíntota de 20 dB/década da $120 \cdot 0.2 = 24\,\text{mV}$ en 200 Hz; el valor exacto de a) está $10\log_{10}1.04 = 0.170\,\text{dB}$ por debajo.
