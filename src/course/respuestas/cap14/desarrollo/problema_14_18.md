*Planteo.*
Una red lineal tiene $H(s) = (7s^2 + s + 4)/(s^3 + 8s^2 + 14s + 5)$, y se piden la magnitud y la fase de $H(j\omega)$ entre 0 y 10 rad/s.
El enunciado propone MATLAB; aquí la función se evalúa con Python, y en lugar del gráfico se dan los valores en algunas frecuencias y el mínimo de la magnitud.

*Ecuaciones.*
Con $s = j\omega$, las partes real e imaginaria de numerador y denominador son

$$
H(j\omega) = \frac{(4 - 7\omega^2) + j\omega}{(5 - 8\omega^2) + j(14\omega - \omega^3)}
$$

Los ceros, raíces de $7s^2 + s + 4$, son complejos: $\omega_n = \sqrt{4/7} = 0.755929\,\text{rad/s}$ y $\zeta = 1/(2\sqrt{28}) = 0.0944911$, poco amortiguados.
Los polos son reales: $s = -0.481801$, $-1.82181$ y $-5.69639$.

*Solución.*
$H(0) = 4/5 = 0.8$, es decir $-1.9382\,\text{dB}$ con fase $0^\circ$.
Valores de la curva:

| $\omega$ (rad/s) | 0.5 | 0.75 | 1 | 2 | 5 | 10 |
|:--|--:|--:|--:|--:|--:|--:|
| $\lvert H \rvert$ (dB) | −10.2494 | −22.5470 | −12.5042 | −2.89266 | −1.46950 | −4.51927 |
| fase (°) | −53.8965 | −1.92339 | 58.5704 | 31.7652 | −17.4260 | −48.0723 |

El par de ceros produce una muesca: la magnitud tiene un mínimo de $-22.5689\,\text{dB}$ en $\omega = 0.75508\,\text{rad/s}$, junto a $\omega_n$, y la fase sube de $-53.8965^\circ$ en 0.5 rad/s a $58.5704^\circ$ en 1 rad/s.

*Verificación.*
En $\omega = 1$, a mano: el numerador vale $-3 + j1$ y el denominador $-3 + j13$, así que $|H| = \sqrt{10}/\sqrt{178} = 0.237023$, es decir $-12.5042\,\text{dB}$, y la fase es $161.565^\circ - 102.995^\circ = 58.5704^\circ$.
En $\omega = \omega_n$ la parte real del numerador se anula y queda $|H| = \omega_n/|0.428571 + j10.1510| = -22.5683\,\text{dB}$, casi el mínimo.
Caso límite: con $\omega \to \infty$, $H \to 7/(j\omega)$, que en 10 rad/s daría $-3.098\,\text{dB}$ y $-90^\circ$; la curva, con $-4.51927\,\text{dB}$ y $-48.0723^\circ$, todavía no llegó a esa asíntota porque el polo de 5.7 rad/s está cerca.
