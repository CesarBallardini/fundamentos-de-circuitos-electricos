*Planteo.*
Se piden las senoides de cuatro fasores, cada uno con su pulsación: a) $\mathbf{V}_1 = 60\angle 15^\circ\,\text{V}$, $\omega = 1$; b) $\mathbf{V}_2 = 6 + j8\,\text{V}$, $\omega = 40$; c) $\mathbf{I}_1 = 2.8e^{-j\pi/3}\,\text{A}$, $\omega = 377$; d) $\mathbf{I}_2 = -0.5 - j1.2\,\text{A}$, $\omega = 10^3$ (en rad/s).

*Ecuaciones.*
Un fasor $A_m\angle\phi$ de pulsación $\omega$ corresponde a $A_m\cos(\omega t + \phi)$; los fasores en forma rectangular o exponencial se pasan antes a forma polar.

*Solución.*
a) $v_1(t) = 60\cos(t + 15^\circ)\,\text{V}$.

b) $6 + j8 = 10\angle 53.13^\circ$: $v_2(t) = 10\cos(40t + 53.13^\circ)\,\text{V}$.

c) $e^{-j\pi/3} = 1\angle -60^\circ$: $i_1(t) = 2.8\cos(377t - 60^\circ)\,\text{A}$.

d) $-0.5 - j1.2$ está en el tercer cuadrante: módulo $\sqrt{0.25 + 1.44} = 1.3$ y ángulo $-180^\circ + \arctan(1.2/0.5) = -180^\circ + 67.3801^\circ = -112.62^\circ$, así que $i_2(t) = 1.3\cos(1000t - 112.6^\circ)\,\text{A}$.

*Verificación.*
Como $\operatorname{Re}\{\mathbf{X}e^{j\omega t}\} = \operatorname{Re}\mathbf{X}\cos\omega t - \operatorname{Im}\mathbf{X}\operatorname{sen}\omega t$, la forma rectangular da directamente $v_2 = 6\cos 40t - 8\operatorname{sen} 40t$ e $i_2 = -0.5\cos 1000t + 1.2\operatorname{sen} 1000t$.
En $t = 0$ valen $6$ y $-0.5$, como $10\cos 53.13^\circ = 6$ y $1.3\cos(-112.62^\circ) = -0.5$; sus derivadas divididas por $\omega$ valen $-8$ y $1.2$, como $-10\operatorname{sen} 53.13^\circ = -8$ y $-1.3\operatorname{sen}(-112.62^\circ) = 1.2$.
