*Planteo.*
En la figura 13.111, la fuente $16\angle 60^\circ\,\text{V}$ ($+$ arriba) envía $\mathbf{I}_1$ por la bobina de $j16\,\Omega$ y el resistor de 10 Ω al borne superior del primario de un transformador ideal 1:2, con el punto del primario abajo y el del secundario arriba.
Del borne superior del secundario, $\mathbf{I}_2$ recorre el resistor de 12 Ω y el capacitor de $-j8\,\Omega$ y entra por el $+$ de la fuente $10\angle 30^\circ\,\text{V}$.
Se piden a) $\mathbf{I}_1$ e $\mathbf{I}_2$ y b) las mismas corrientes con el punto de uno de los devanados cambiado (se pasa el del primario arriba).

*Ecuaciones.*
Con $n = 2$, la tensión del secundario (de arriba hacia abajo) es $\mathbf{V}_2 = (12 - j8)\,\mathbf{I}_2 + 10\angle 30^\circ$.
a) $\mathbf{V}_1$ (arriba) tiene el $+$ en el borne sin punto y $\mathbf{V}_2$ en el punto: $\mathbf{V}_2 = -2\mathbf{V}_1$; $\mathbf{I}_1$ sale por el punto del primario e $\mathbf{I}_2$ por el del secundario: $\mathbf{I}_2 = -\mathbf{I}_1/2$.
b) Con el punto del primario arriba, $\mathbf{V}_2 = 2\mathbf{V}_1$ e $\mathbf{I}_2 = \mathbf{I}_1/2$.
Reflejando el secundario al primario, su impedancia pasa como $(12 - j8)/4 = 3 - j2\,\Omega$ y su fuente como $10\angle 30^\circ/2 = 5\angle 30^\circ\,\text{V}$, con el signo que dan los puntos:

$$
\text{a)}\ \ \mathbf{V}_1 = (3 - j2)\,\mathbf{I}_1 - 5\angle 30^\circ,
\qquad
\text{b)}\ \ \mathbf{V}_1 = (3 - j2)\,\mathbf{I}_1 + 5\angle 30^\circ
$$

y la malla del primario es $16\angle 60^\circ = (10 + j16)\,\mathbf{I}_1 + \mathbf{V}_1$.

*Solución.*
a) Con $16\angle 60^\circ + 5\angle 30^\circ = 12.3301 + j16.3564\,\text{V}$ y $13 + j14 = 19.105\angle 47.1211^\circ\,\Omega$:

$$
\mathbf{I}_1 = \frac{20.4833\angle 52.9895^\circ}{19.105\angle 47.1211^\circ} = 1.07214\angle 5.86842^\circ\,\text{A},
\qquad
\mathbf{I}_2 = -\frac{\mathbf{I}_1}{2} = 0.536071\angle -174.132^\circ\,\text{A}
$$

b) Con $16\angle 60^\circ - 5\angle 30^\circ = 3.66987 + j11.3564 = 11.9347\angle 72.0915^\circ\,\text{V}$:

$$
\mathbf{I}_1 = 0.624688\angle 24.9704^\circ\,\text{A},
\qquad
\mathbf{I}_2 = \frac{\mathbf{I}_1}{2} = 0.312344\angle 24.9704^\circ\,\text{A}
$$

*Verificación.*
Balance de potencia activa en cada caso: la fuente de 16 V entrega $\operatorname{Re}(16\angle 60^\circ\,\mathbf{I}_1^*)$, la de 10 V recibe $\operatorname{Re}(10\angle 30^\circ\,\mathbf{I}_2^*)$ y los resistores disipan $10|\mathbf{I}_1|^2 + 12|\mathbf{I}_2|^2$ (sin el factor $\tfrac{1}{2}$, que afectaría a todos por igual).
a) $10.0511 = 14.9434 - 4.89224$: la fuente de 10 V también entrega potencia; b) $8.18448 = 5.07306 + 3.11141$: la de 10 V absorbe.
La netlist de la caja simula los dos casos y da las mismas corrientes.
