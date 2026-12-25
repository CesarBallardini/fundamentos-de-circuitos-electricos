*Planteo.*
Una carga de motores de inducción toma 80 kW de una línea de 220 V rms y 60 Hz con factor de potencia 0.72 atrasado.
Se pide el capacitor en paralelo que eleva el factor de potencia a 0.92; como indica la nota, se toma el fp final todavía atrasado, que es el capacitor más chico.

*Ecuaciones.*
El capacitor no cambia la potencia promedio; sólo reduce la reactiva, de $Q_1 = P\tan\theta_1$ a $Q_2 = P\tan\theta_2$:

$$
Q_C = P(\tan\theta_1 - \tan\theta_2),
\qquad
C = \frac{Q_C}{\omega V_{rms}^2}
$$

con $\theta_1 = \cos^{-1}0.72$, $\theta_2 = \cos^{-1}0.92$ y $\omega = 2\pi \cdot 60 = 376.991\,\text{rad/s}$.

*Solución.*
$\tan\theta_1 = 0.963853$ y $\tan\theta_2 = 0.425998$, así que $Q_1 = 77108.2\,\text{VAR}$, $Q_2 = 34079.9\,\text{VAR}$ y

$$
Q_C = 80000(0.963853 - 0.425998) = 43028.4\,\text{VAR}
$$

$$
C = \frac{43028.4}{376.991 \cdot 220^2} = 2.35819\,\text{mF}
$$

*Verificación.*
Con el capacitor, la potencia compleja es $80000 + j34079.9\,\text{VA}$, de módulo $86956.5\,\text{VA}$, y $80000/86956.5 = 0.92$, el fp pedido.
La corriente de línea baja de $111111/220 = 505.051\,\text{A}$ a $86956.5/220 = 395.257\,\text{A}$ rms.
