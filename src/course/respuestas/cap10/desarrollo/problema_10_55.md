*Planteo.*
Figura 10.98 a): la fuente de $50\angle 30^\circ\,\text{V}$ ($+$ arriba) llega por la reactancia de $j20\,\Omega$ a un nodo del que baja la reactancia de $-j10\,\Omega$; de ese nodo sale el resistor de 10 Ω hasta el terminal $a$, y $b$ es la referencia.
Figura 10.98 b): la fuente de $4\angle 0^\circ\,\text{A}$ (flecha hacia arriba) y el resistor de 8 Ω están en paralelo; de su nodo superior sale la reactancia de $-j5\,\Omega$ hasta $a$, del que baja la reactancia de $j10\,\Omega$ hasta $b$.
Se piden los equivalentes de Thevenin y de Norton en $a$-$b$ de cada circuito.

*Tensión de circuito abierto.*
a) Sin corriente por los 10 Ω, $\mathbf{V}_{Th}$ es la tensión del capacitor, por un divisor:

$$
\mathbf{V}_{Th} = 50\angle 30^\circ\,\frac{-j10}{j20 - j10} = -50\angle 30^\circ = 50\angle -150^\circ = -43.3013 - j25\,\text{V}
$$

b) La fuente alimenta los 8 Ω en paralelo con la rama $-j5 + j10 = j5\,\Omega$; el nodo superior queda en $4\,(8 \parallel j5) = 8.98876 + j14.382\,\text{V}$, y el divisor de esa rama da

$$
\mathbf{V}_{Th} = (8.98876 + j14.382)\,\frac{j10}{j5} = 17.9775 + j28.764 = 33.9199\angle 57.9946^\circ\,\text{V}
$$

*Impedancia de Thevenin.*
a) Con la fuente en corto, $\mathbf{Z}_{Th} = 10 + j20 \parallel (-j10) = 10 + 200/(j10) = 10 - j20\,\Omega$.
b) Con la fuente abierta, $\mathbf{Z}_{Th} = j10 \parallel (8 - j5) = 8.98876 + j4.38202 = 10\angle 25.9892^\circ\,\Omega$.

*Solución.*
$\mathbf{Z}_N = \mathbf{Z}_{Th}$ e $\mathbf{I}_N = \mathbf{V}_{Th}/\mathbf{Z}_{Th}$:

$$
\text{a) } \mathbf{I}_N = \frac{-43.3013 - j25}{10 - j20} = 0.133975 - j2.23205 = 2.23607\angle -86.5651^\circ\,\text{A}
$$

$$
\text{b) } \mathbf{I}_N = \frac{17.9775 + j28.764}{8.98876 + j4.38202} = 2.8764 + j1.79775 = 3.39199\angle 32.0054^\circ\,\text{A}
$$

*Verificación.*
Corriente de cortocircuito calculada directamente.
a) Con $a$-$b$ en corto, la fuente ve $j20 + (-j10 \parallel 10) = 5 + j15\,\Omega$; el nodo queda en $50\angle 30^\circ\,(5 - j5)/(5 + j15) = 1.33975 - j22.3205\,\text{V}$, y por los 10 Ω pasan $0.133975 - j2.23205\,\text{A}$.
b) Con $a$-$b$ en corto, la reactancia de $j10\,\Omega$ queda anulada y un divisor de corriente da $4 \cdot 8/(8 - j5) = 2.8764 + j1.79775\,\text{A}$.
Las dos coinciden con $\mathbf{I}_N$, y la netlist de la caja simula ambos circuitos.
El apéndice G imprime en a) $\mathbf{Z}_N = \mathbf{Z}_{Th} = 22.63\angle -63.43^\circ\,\Omega$: dígitos traspuestos de $22.36\angle -63.43^\circ\,\Omega$ ($10 - j20\,\Omega$); los $\mathbf{V}_{Th}$ e $\mathbf{I}_N$ impresos coinciden con los de arriba.
