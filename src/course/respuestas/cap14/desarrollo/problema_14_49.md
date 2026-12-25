*Planteo.*
Un filtro pasabajas tiene $\mathbf{H}(\omega) = 4/(2 + j10\omega)$.
Se piden su frecuencia de corte, y la ganancia en dB y la fase en $\omega = 2\,\text{rad/s}$.

*Ecuaciones.*
Al dividir por 2 queda la forma estándar de un pasabajas de primer orden:

$$
\mathbf{H}(\omega) = \frac{2}{1 + j5\omega} = \frac{2}{1 + j\omega/\omega_c},
\qquad
\omega_c = \frac{1}{5} = 0.2\,\text{rad/s}
$$

*Solución.*
En $\omega = 2$:

$$
\mathbf{H} = \frac{2}{1 + j10},
\qquad
|\mathbf{H}| = \frac{2}{\sqrt{101}} = 0.199007 \Rightarrow -14.0226\,\text{dB},
\qquad
\phi = -\arctan 10 = -84.2894^\circ
$$

*Verificación.*
En $\omega_c$, $|\mathbf{H}| = 2/\sqrt{2}$, 3 dB menos que los $20\log_{10} 2 = 6.0206\,\text{dB}$ de cd.
$\omega = 2$ está una década sobre la esquina: la asíntota da $6.0206 - 20 = -13.9794\,\text{dB}$ y la curva exacta, 0.043 dB menos; la fase está cerca de los $-90^\circ$ de alta frecuencia.
