*Planteo.*
Una bobina de 10 mH y 20 Ω de resistencia está en serie con un capacitor $C$ y un generador de 120 V rms (esquema propio).
Se piden a) la $C$ que hace resonar el circuito en 15 kHz, b) la corriente de la bobina en la resonancia y c) el $Q$ del circuito.

*Ecuaciones.*
En la resonancia las reactancias de la bobina y del capacitor se anulan entre sí y la impedancia es sólo $R$:

$$
\omega_0 = \frac{1}{\sqrt{LC}} \Rightarrow C = \frac{1}{\omega_0^2 L},
\qquad
I = \frac{V}{R},
\qquad
Q = \frac{\omega_0 L}{R}
$$

con $\omega_0 = 2\pi \cdot 15000 = 94247.8\,\text{rad/s}$.

*Solución.*
a)

$$
C = \frac{1}{94247.8^2 \cdot 0.01} = \frac{1}{8.88264 \times 10^{9} \cdot 0.01} = 11.2579\,\text{nF}
$$

b) $I = 120/20 = 6\,\text{A}$ rms.

c)

$$
Q = \frac{94247.8 \cdot 0.01}{20} = \frac{942.478}{20} = 47.1239
$$

*Verificación.*
Con la $C$ hallada, $1/(\omega_0 C) = 942.478\,\Omega$, igual a $\omega_0 L$: las reactancias se cancelan.
En la resonancia la tensión del capacitor es $I/(\omega_0 C) = 6 \cdot 942.478 = 5654.87\,\text{V}$ rms, y $Q$ veces la del generador también da $47.1239 \cdot 120 = 5654.87\,\text{V}$: es la propiedad del RLC en serie que define $Q$ como factor de sobretensión.
La netlist de la caja simula el circuito con la $C$ hallada y da el mismo $Q$.
