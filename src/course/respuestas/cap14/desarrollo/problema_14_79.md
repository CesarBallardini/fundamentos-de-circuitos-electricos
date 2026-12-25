*Planteo.*
En la figura 14.96, desde los bornes de entrada se recorren en serie el resistor de 5 Ω, el resistor de 4 Ω en paralelo con la fuente de tensión controlada $3\mathbf{V}_o$ (el $+$ a la izquierda), el capacitor de 0.1 F y la bobina de 2 H, cuya tensión es $\mathbf{V}_o$.
Se piden a) $\mathbf{Z}_{en}(s)$ y b) $\mathbf{Z}_{en}(s)$ y $\omega_0$ con los elementos escalados por $K_m = 10$ y $K_f = 100$.

*Ecuaciones.*
Con $\mathbf{I}$ la corriente de entrada, que recorre todo el lazo, la fuente controlada fija la tensión de su paralelo en $3\mathbf{V}_o$, sea cual sea la corriente del resistor de 4 Ω, que no influye en $\mathbf{Z}_{en}$; además $\mathbf{V}_o = 2s\,\mathbf{I}$.
La LTK por el lazo da

$$
\mathbf{V} = 5\mathbf{I} + 3\mathbf{V}_o + \frac{\mathbf{I}}{0.1s} + 2s\,\mathbf{I} = \left(5 + 6s + \frac{10}{s} + 2s\right)\mathbf{I}
$$

*Solución.*
a)

$$
\mathbf{Z}_{en}(s) = \frac{8s^2 + 5s + 10}{s}\,\Omega
$$

b) El escalamiento lleva los resistores a 50 Ω y 40 Ω, la bobina a $(10/100) \cdot 2 = 0.2\,\text{H}$ y el capacitor a $0.1/(10 \cdot 100) = 0.1\,\text{mF}$; la ganancia de la fuente controlada, 3, no tiene unidad y no cambia.
Con la misma LTK:

$$
\mathbf{Z}_{en}'(s) = 50 + 3 \cdot 0.2s + \frac{10^4}{s} + 0.2s = \frac{0.8s^2 + 50s + 10^4}{s}\,\Omega
$$

En $s = j\omega$ la parte imaginaria, $0.8\omega - 10^4/\omega$, se anula en

$$
\omega_0 = \sqrt{\frac{10^4}{0.8}} = 111.803\,\text{rad/s}
$$

*Verificación.*
El escalamiento cumple $\mathbf{Z}_{en}'(s) = K_m\mathbf{Z}_{en}(s/K_f) = 10 \cdot 100\,(8s^2/10^4 + 0.05s + 10)/s$, la misma expresión de b).
La resonancia original, $\sqrt{10/8} = 1.11803\,\text{rad/s}$, multiplicada por $K_f = 100$ da el $\omega_0$ hallado; allí $\mathbf{Z}_{en}' = 50\,\Omega$, real.
En $s = j1$, la LTK con $\mathbf{I} = 1\,\text{A}$ da $5 + 3 \cdot j2 - j10 + j2 = 5 - j2\,\Omega$, igual a la fórmula de a).
La netlist de la caja simula el circuito escalado y da el mismo $\omega_0$.
