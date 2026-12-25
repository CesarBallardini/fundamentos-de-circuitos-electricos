*Planteo.*
Se pide diseñar un filtro pasabanda RLC en serie (esquema propio): la bobina $L$ y el capacitor de 80 pF en serie, con la salida $v_o$ en el resistor $R$.
Las frecuencias de corte son $f_1 = 10\,\text{kHz}$ y $f_2 = 11\,\text{kHz}$; se piden $R$, $L$ y $Q$.

*Ecuaciones.*
Para el RLC en serie con la salida en $R$, las frecuencias de corte son las de media potencia, y

$$
\omega_0 = \sqrt{\omega_1\omega_2} = \frac{1}{\sqrt{LC}},
\qquad
B = \omega_2 - \omega_1 = \frac{R}{L},
\qquad
Q = \frac{\omega_0}{B}
$$

*Solución.*
Con $\omega_1 = 2\pi \cdot 10^4 = 62831.9\,\text{rad/s}$ y $\omega_2 = 2\pi \cdot 1.1 \times 10^4 = 69115.0\,\text{rad/s}$,

$$
\omega_0 = 2\pi\sqrt{10 \cdot 11}\,\text{krad/s} = 2\pi \cdot 10488.09 = 65898.6\,\text{rad/s},
\qquad
B = 2\pi \cdot 1000 = 6283.19\,\text{rad/s}
$$

$$
L = \frac{1}{\omega_0^2 C} = \frac{1}{65898.6^2 \cdot 80 \times 10^{-12}} = 2.87844\,\text{H},
\qquad
R = BL = 6283.19 \cdot 2.87844 = 18085.8\,\Omega
$$

$$
Q = \frac{65898.6}{6283.19} = 10.4881
$$

*Verificación.*
Por otra fórmula del RLC en serie, $Q = \dfrac{1}{R}\sqrt{\dfrac{L}{C}} = \dfrac{\sqrt{2.87844/(80 \times 10^{-12})}}{18085.8} = 10.4881$.
Las frecuencias de media potencia del diseño, $\mp B/2 + \sqrt{\omega_0^2 + (B/2)^2}$, devuelven 62831.9 y 69115.0 rad/s, es decir 10 y 11 kHz.
Con $Q \approx 10.5$ la banda es casi simétrica: la media aritmética de las esquinas, 10.5 kHz, supera a $f_0 = 10.4881\,\text{kHz}$ en 0.11 %.
La netlist de la caja simula el diseño y da el mismo $Q$.
