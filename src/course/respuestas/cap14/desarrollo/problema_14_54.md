*Planteo.*
Se pide diseñar un filtro pasivo rechazabanda con $\omega_0 = 10\,\text{rad/s}$ y $Q = 20$.
Se usa un RLC en serie (esquema propio): el resistor $R$ en serie y la salida $v_o$ en la rama de $L$ y $C$ en serie.
Son dos condiciones para tres elementos: uno se elige, y aquí se toma $R = 10\,\Omega$; hay otros diseños válidos.

*Ecuaciones.*
El divisor de tensión entre $R$ y la rama LC da

$$
\mathbf{H}(s) = \frac{sL + 1/(sC)}{R + sL + 1/(sC)} = \frac{s^2 + 1/(LC)}{s^2 + sR/L + 1/(LC)}
$$

un rechazabanda con

$$
\omega_0 = \frac{1}{\sqrt{LC}},
\qquad
B = \frac{R}{L} = \frac{\omega_0}{Q}
$$

*Solución.*

$$
B = \frac{10}{20} = 0.5\,\text{rad/s},
\qquad
L = \frac{R}{B} = \frac{10}{0.5} = 20\,\text{H},
\qquad
C = \frac{1}{\omega_0^2 L} = \frac{1}{100 \cdot 20} = 0.5\,\text{mF}
$$

Con otra $R$, el diseño es $L = 2R\,\text{H}$ y $C = 1/(100\,L)$, con los mismos $\omega_0$ y $Q$.

*Verificación.*
Con los valores hallados, $1/\sqrt{20 \cdot 0.0005} = 10\,\text{rad/s}$ y $Q = \omega_0 L/R = 10 \cdot 20/10 = 20$, por otra fórmula.
En $\omega_0$ la rama LC es un cortocircuito ($j\omega_0 L + 1/(j\omega_0 C) = j200 - j200 = 0$) y $\mathbf{H}(j\omega_0) = 0$; casos límite: en cd el capacitor es un circuito abierto y a frecuencia muy alta lo es la bobina, sin corriente por $R$, así que $\mathbf{H} \to 1$ en los dos extremos.
Los bordes de la banda rechazada, $\mp 0.25 + \sqrt{10^2 + 0.25^2}$, son 9.75312 y 10.2531 rad/s, separados por $B = 0.5\,\text{rad/s}$.
