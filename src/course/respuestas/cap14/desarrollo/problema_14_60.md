*Planteo.*
Se pide la función de transferencia de un filtro pasaaltas de primer orden con ganancia 10 en la banda de paso y frecuencia de corte $\omega_c = 50\,\text{rad/s}$.
No se da un circuito: la función sale de la forma general del pasaaltas de primer orden.

*Ecuaciones.*
Un pasaaltas de primer orden tiene un cero en el origen y un polo en $-\omega_c$:

$$
\mathbf{H}(s) = K\,\frac{s}{s + \omega_c},
\qquad
\mathbf{H}(\infty) = K,
\qquad
|\mathbf{H}(j\omega_c)| = \frac{K}{\sqrt{2}}
$$

*Solución.*
Con $K = 10$ y $\omega_c = 50\,\text{rad/s}$,

$$
\mathbf{H}(s) = \frac{10s}{s + 50}
$$

Un pasaaltas inversor da $-10s/(s + 50)$, con el mismo módulo.

*Verificación.*
En el corte, $|\mathbf{H}(j50)| = 10 \cdot 50/\sqrt{50^2 + 50^2} = 7.07107 = 10/\sqrt{2}$, 3 dB por debajo de la banda de paso.
Casos límite: $\mathbf{H}(0) = 0$; en $\omega = 5000\,\text{rad/s}$, cien veces el corte, $|\mathbf{H}| = 9.9995$, ya casi la ganancia 10; en $\omega = 0.5\,\text{rad/s}$, cien veces por debajo, $|\mathbf{H}| = 0.099995$, la asíntota de 20 dB/década que pasa por 10 en $\omega_c$.
