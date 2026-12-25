*Planteo.*
En el pasabanda doblemente sintonizado de la figura 14.112, la fuente de $1\angle 0^\circ\,\text{V}$ alimenta en serie el resistor de 40 Ω, la bobina de 1.24 mH y el capacitor de 0.2 µF; a la salida $\mathbf{V}_o$ están en paralelo el capacitor de 2 µF y la rama del resistor de 4 Ω en serie con la bobina de 0.124 mH.
Se pide el diagrama de magnitud de $\mathbf{V}_o(\omega)$, que la caja obtiene con un barrido de ca.

*Ecuaciones.*
La rama en serie y el paralelo de salida valen

$$
\mathbf{Z}_1 = 40 + 1.24 \times 10^{-3}s + \frac{1}{0.2 \times 10^{-6}s},
\qquad
\mathbf{Z}_p = \frac{1}{2 \times 10^{-6}s} \parallel (4 + 0.124 \times 10^{-3}s)
$$

y el divisor de tensión da $\mathbf{V}_o = \mathbf{Z}_p/(\mathbf{Z}_1 + \mathbf{Z}_p)$ por volt de la fuente.

*Solución.*
Con el denominador común,

$$
\mathbf{V}_o(s) = \frac{4.032 \times 10^8 s^2 + 1.301 \times 10^{13} s}{s^4 + 6.452 \times 10^4 s^3 + 9.508 \times 10^9 s^2 + 2.732 \times 10^{14} s + 1.626 \times 10^{19}}\,\text{V}
$$

Las dos secciones sintonizan en la misma frecuencia, $1/\sqrt{1.24 \times 10^{-3} \cdot 0.2 \times 10^{-6}} = 1/\sqrt{0.124 \times 10^{-3} \cdot 2 \times 10^{-6}} = 63500.6\,\text{rad/s}$ (10.1 kHz).
Halladas numéricamente, el módulo tiene un solo máximo, $|\mathbf{V}_o| = 0.315435\,\text{V}$ en $\omega = 66953.0\,\text{rad/s}$, y cae a $0.315435/\sqrt{2}$ en 51271.0 y 81410.1 rad/s: un ancho de banda de 30139 rad/s, ancho, como corresponde a un filtro de factor de calidad bajo.

*Verificación.*
Casos límite: en cd el capacitor de 0.2 µF es un circuito abierto, y a frecuencia muy alta el de 2 µF pone la salida en cortocircuito: $\mathbf{V}_o \to 0$ en los dos extremos.
El divisor con las impedancias evaluado en las tres frecuencias halladas da 0.315435 V en el máximo y 0.223046 V en cada borde, $0.315435/\sqrt{2}$.
La netlist de la caja barre la frecuencia y da el mismo máximo.
