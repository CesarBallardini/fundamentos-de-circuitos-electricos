*Planteo.*
Las tensiones $v_1 = 10\cos(50t - \pi/3)\,\text{V}$ y $v_2 = 12\cos(50t + 30^\circ)\,\text{V}$ están en serie; se pide $v = v_1 + v_2$.
Como tienen la misma frecuencia, la suma se hace con fasores.

*Ecuaciones.*
Con $\pi/3\,\text{rad} = 60^\circ$, los fasores son

$$
\mathbf{V}_1 = 10\angle -60^\circ = 5 - j8.66025,
\qquad
\mathbf{V}_2 = 12\angle 30^\circ = 10.3923 + j6
$$

*Solución.*

$$
\mathbf{V} = \mathbf{V}_1 + \mathbf{V}_2 = 15.3923 - j2.66025 = 15.62\angle -9.806^\circ\,\text{V}
$$

y de vuelta al tiempo, $v(t) = 15.62\cos(50t - 9.806^\circ)\,\text{V}$.

*Verificación.*
Los dos fasores están en cuadratura ($30^\circ - (-60^\circ) = 90^\circ$), así que el módulo de la suma es $\sqrt{10^2 + 12^2} = 15.6205$ y su ángulo $-60^\circ + \arctan(12/10) = -60^\circ + 50.1944^\circ = -9.8056^\circ$.
En $t = 0$: $10\cos(-60^\circ) + 12\cos 30^\circ = 5 + 10.3923 = 15.3923$ y $15.6205\cos(-9.8056^\circ) = 15.3923$.
