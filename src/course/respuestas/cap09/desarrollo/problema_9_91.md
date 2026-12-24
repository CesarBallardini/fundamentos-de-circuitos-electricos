*Planteo.*
En la figura 9.91, el resistor de 300 Ω está en paralelo con el inductor de 20 µH, y un capacitor $C$ se conecta en serie con ese paralelo.
Se pide $C$ para que la impedancia neta sea resistiva a 10 MHz.

*Ecuaciones.*
El paralelo tiene una impedancia $\mathbf{Z}_p = R_p + jX_p$ con $X_p > 0$; el capacitor en serie aporta $-j/(\omega C)$.
La impedancia neta es real cuando

$$
X_p - \frac{1}{\omega C} = 0
\;\Rightarrow\;
C = \frac{1}{\omega X_p}
$$

*Solución.*
A 10 MHz, $\omega = 2\pi \cdot 10^7 = 6.28319 \times 10^7\,\text{rad/s}$ y $j\omega L = j6.28319 \times 10^7 \cdot 20 \times 10^{-6} = j1256.64\,\Omega$:

$$
\mathbf{Z}_p = \frac{300 \cdot j1256.64}{300 + j1256.64} = 283.824 + j67.7580\,\Omega
$$

$$
C = \frac{1}{6.28319 \times 10^7 \cdot 67.7580} = 2.34887 \times 10^{-10}\,\text{F} = 234.887\,\text{pF}
$$

*Verificación.*
Con ese capacitor, $1/(\omega C) = 67.7580\,\Omega$ y la impedancia neta es $283.824 + j67.7580 - j67.7580 = 283.824\,\Omega$, resistiva.
La parte real del paralelo se obtiene también como $R X_L^2/(R^2 + X_L^2) = 300 \cdot 1256.64^2/(300^2 + 1256.64^2) = 283.824\,\Omega$, y la imaginaria como $R^2 X_L/(R^2 + X_L^2) = 67.7580\,\Omega$.
No lleva netlist: la respuesta es el componente que hace resistiva la impedancia, no una magnitud que la simulación calcule.
