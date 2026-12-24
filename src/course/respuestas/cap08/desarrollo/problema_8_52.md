*Planteo.*
Se da la respuesta escalón de un *RLC* en paralelo, $v = 10 + 20e^{-300t}(\cos 400t - 2\sin 400t)\,\text{V}$, y el inductor, de 50 mH.
Se piden $R$ y $C$.

*Ecuaciones.*
La respuesta natural $e^{-\alpha t}(A\cos\omega_d t + B\sin\omega_d t)$ corresponde a las raíces $-\alpha \pm j\omega_d$ de $s^2 + 2\alpha s + \omega_0^2 = 0$, con, en el *RLC* en paralelo,

$$
\alpha = \frac{1}{2RC},
\qquad
\omega_0^2 = \frac{1}{LC} = \alpha^2 + \omega_d^2
$$

De la expresión se leen $\alpha = 300\,\text{s}^{-1}$ y $\omega_d = 400\,\text{rad/s}$.

*Solución.*

$$
\omega_0 = \sqrt{300^2 + 400^2} = 500\,\text{rad/s},
\qquad
C = \frac{1}{\omega_0^2 L} = \frac{1}{250\,000 \cdot 0.05} = 80\,\mu\text{F}
$$

$$
R = \frac{1}{2\alpha C} = \frac{1}{2 \cdot 300 \cdot 80 \times 10^{-6}} = 20.833333\,\Omega
$$

*Verificación.*
Con $R = 20.833333\,\Omega$, $L = 50\,\text{mH}$ y $C = 80\,\mu\text{F}$, la ecuación característica es $s^2 + s/(RC) + 1/(LC) = s^2 + 600s + 250\,000 = 0$, cuyas raíces son $-300 \pm j400$, las de la respuesta dada.
