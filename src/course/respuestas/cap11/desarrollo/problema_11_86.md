*Planteo.*
Un transmisor entrega la potencia máxima a su antena cuando ésta equivale a 75 Ω en serie con 4 µH, a 4.12 MHz.
Se pide la impedancia interna del transmisor.

*Ecuaciones.*
La transferencia de potencia máxima pide que la carga sea la conjugada de la impedancia interna, $\mathbf{Z}_L = \mathbf{Z}_{int}^*$, es decir

$$
\mathbf{Z}_{int} = \mathbf{Z}_L^* = R - j\omega L,
\qquad
\omega = 2\pi \cdot 4.12 \times 10^6 = 2.58867 \times 10^7\,\text{rad/s}
$$

*Solución.*
$\omega L = 2.58867 \times 10^7 \cdot 4 \times 10^{-6} = 103.547\,\Omega$, así que

$$
\mathbf{Z}_{int} = 75 - j103.547 = 127.855\angle -54.0838^\circ\,\Omega
$$

La reactancia negativa equivale, a esa frecuencia, a un capacitor de $C = 1/(\omega \cdot 103.547) = 373.066\,\text{pF}$ en serie con 75 Ω.

*Verificación.*
La suma $\mathbf{Z}_{int} + \mathbf{Z}_L = 150\,\Omega$ es real: el circuito queda en resonancia serie, $\omega = 1/\sqrt{LC}$, y la corriente es la máxima posible para una carga de resistencia fija.
En efecto, $1/\sqrt{4 \times 10^{-6} \cdot 373.066 \times 10^{-12}} = 2.58867 \times 10^7\,\text{rad/s}$, la frecuencia de trabajo.
