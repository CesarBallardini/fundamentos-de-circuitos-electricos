*Planteo.*
En la figura 14.85, la fuente $\mathbf{I}$ alimenta el nodo $a$, del que bajan el resistor de 1 Ω y la bobina de 1 H; un resistor de 1 Ω lleva al nodo $b$, del que bajan el capacitor de 1 F y el resistor de 1 Ω de la salida $\mathbf{V}_o$.
Se pide el módulo de la respuesta en frecuencia, $\mathbf{H} = \mathbf{V}_o/\mathbf{I}$.

*Ecuaciones.*
LCK en $b$ y en $a$:

$$
\mathbf{V}_a - \mathbf{V}_b = \mathbf{V}_b(s + 1),
\qquad
\mathbf{I} = \mathbf{V}_a\left(1 + \frac{1}{s}\right) + (\mathbf{V}_a - \mathbf{V}_b)
$$

*Solución.*
La primera da $\mathbf{V}_a = \mathbf{V}_b(s + 2)$, y la segunda, $\mathbf{I} = \mathbf{V}_b[(s + 2)(2 + 1/s) - 1] = 2\mathbf{V}_b(s^2 + 2s + 1)/s$:

$$
\mathbf{H}(s) = \frac{0.5s}{(s + 1)^2}\,\Omega,
\qquad
|\mathbf{H}(j\omega)| = \frac{0.5\,\omega}{1 + \omega^2}
$$

Es un pasabanda: el módulo es máximo en $\omega = 1\,\text{rad/s}$, donde vale $0.25\,\Omega$.
Cae a $0.25/\sqrt{2}$ donde $\omega^2 - 2\sqrt{2}\,\omega + 1 = 0$, es decir en

$$
\omega_1 = \sqrt{2} - 1 = 0.414214\,\text{rad/s},
\qquad
\omega_2 = \sqrt{2} + 1 = 2.41421\,\text{rad/s}
$$

*Verificación.*
Casos límite: en cd la bobina pone $a$ a tierra, y a frecuencia muy alta el capacitor pone $b$ a tierra: $\mathbf{V}_o \to 0$ en los dos extremos.
Las frecuencias halladas cumplen $\omega_1\omega_2 = 1$, el cuadrado de la frecuencia del máximo, y en $\omega_1$ el módulo es $0.5 \cdot 0.414214/(1 + 0.171573) = 0.176777 = 0.25/\sqrt{2}$.
La netlist de la caja barre la frecuencia y da el mismo máximo y las mismas $\omega_1$ y $\omega_2$.
