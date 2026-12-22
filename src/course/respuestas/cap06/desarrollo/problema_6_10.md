*Planteo.*
La tensión de un capacitor de 2 mF es el trapecio de la figura 6.47: sube de 0 a 16 V en 1 µs, se mantiene hasta 3 µs y baja a 0 en 4 µs.
Se pide la corriente, con la convención pasiva.
Las corrientes resultan de decenas de kiloamperes porque las rampas duran microsegundos sobre 2 mF; se resuelve con los datos impresos.

*Ecuaciones.*
En cada tramo recto, $i = C\,\Delta v/\Delta t$.

*Solución.*

$$
0 < t < 1\,\mu\text{s}: \quad \frac{16}{10^{-6}} = 1.6 \times 10^7\,\text{V/s}, \quad i = 2 \times 10^{-3} \cdot 1.6 \times 10^7 = 32\,\text{kA}
$$

$$
1 < t < 3\,\mu\text{s}: \quad i = 0
$$

$$
3 < t < 4\,\mu\text{s}: \quad \frac{-16}{10^{-6}} = -1.6 \times 10^7\,\text{V/s}, \quad i = -32\,\text{kA}
$$

Fuera de $0 < t < 4\,\mu\text{s}$ la corriente es nula.

*Verificación.*
La carga del primer pulso, $32\,\text{kA} \cdot 1\,\mu\text{s} = 32\,\text{mC}$, sobre 2 mF da 16 V, la meseta; el segundo pulso devuelve la misma carga y la tensión vuelve a 0.
