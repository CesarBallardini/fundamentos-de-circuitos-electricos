*Planteo.*
En el esquema, un sistema trifásico de 208 V eficaces de línea alimenta una estrella balanceada $\mathbf{Z}_L$ que toma en total 12 kW con factor de potencia 0.6 en adelanto.
Se piden la corriente de línea y la impedancia de la carga.

*Ecuaciones.*
La potencia aparente total da la corriente, y la tensión de fase sobre la corriente da el módulo de la impedancia; su ángulo es $-\arccos(0.6)$, negativo porque la corriente adelanta (carga capacitiva):

$$
|\mathbf{S}| = \frac{P}{\text{fp}}, \qquad I_L = \frac{|\mathbf{S}|}{\sqrt{3}\,V_L}, \qquad |\mathbf{Z}_L| = \frac{V_p}{I_L}, \quad V_p = \frac{V_L}{\sqrt{3}}
$$

*Solución.*
$|\mathbf{S}| = 12\,000/0.6 = 20\,000\,\text{VA}$ y

$$
I_L = \frac{20\,000}{\sqrt{3} \cdot 208} = 55.5144\,\text{A}
$$

Con $V_p = 120.089\,\text{V}$, $|\mathbf{Z}_L| = 120.089/55.5144 = 2.1632\,\Omega$ y

$$
\mathbf{Z}_L = 2.1632\angle -53.1301^\circ = 1.29792 - j1.73056\,\Omega
$$

*Verificación.*
Potencia de la carga hallada: $3I_L^2\operatorname{Re}(\mathbf{Z}_L) = 3 \cdot 55.5144^2 \cdot 1.29792 = 12\,000\,\text{W}$ y $3I_L^2\operatorname{Im}(\mathbf{Z}_L) = -16\,000\,\text{var}$, con $\cos(\arctan(16/12)) = 0.6$.
