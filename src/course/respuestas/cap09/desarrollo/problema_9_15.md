*Planteo.*
Se piden tres determinantes:
a) $\begin{vmatrix} 10 + j6 & 2 - j3 \\ -5 & -1 + j \end{vmatrix}$, b) $\begin{vmatrix} 20\angle -30^\circ & -4\angle -10^\circ \\ 16\angle 0^\circ & 3\angle 45^\circ \end{vmatrix}$ y c) $\begin{vmatrix} 1 - j & -j & 0 \\ j & 1 & -j \\ 1 & j & 1 + j \end{vmatrix}$.

*Ecuaciones.*
Un determinante $2 \times 2$ vale $ad - bc$; el $3 \times 3$ se desarrolla por cofactores de la primera fila:

$$
\det = a_{11}(a_{22}a_{33} - a_{23}a_{32}) - a_{12}(a_{21}a_{33} - a_{23}a_{31}) + a_{13}(a_{21}a_{32} - a_{22}a_{31})
$$

*Solución.*
a) $(10 + j6)(-1 + j) = -16 + j4$ y $(2 - j3)(-5) = -10 + j15$:

$$
z = -16 + j4 - (-10 + j15) = -6 - j11 = 12.53\angle -118.61^\circ
$$

b) $ad = (20\angle -30^\circ)(3\angle 45^\circ) = 60\angle 15^\circ = 57.9555 + j15.5291$ y $bc = (-4\angle -10^\circ)(16) = -64\angle -10^\circ = -63.0277 + j11.1135$:

$$
z = 120.983 + j4.41566 = 121.1\angle 2.09^\circ
$$

c) Los menores de la primera fila son $1 \cdot (1 + j) - (-j)(j) = j$ y $j(1 + j) - (-j)(1) = -1 + j2$; el tercer término se anula porque $a_{13} = 0$:

$$
z = (1 - j)(j) - (-j)(-1 + j2) = (1 + j) + (-2 - j) = -1
$$

*Verificación.*
a) En forma polar, $(11.6619\angle 30.9638^\circ)(1.41421\angle 135^\circ) = 16.4924\angle 165.964^\circ = -16 + j4$, el primer producto.
b) En forma rectangular, $(17.3205 - j10)(2.12132 + j2.12132) = 57.9555 + j15.5291$, el mismo $ad$.
c) Con la regla de Sarrus: $a_{11}a_{22}a_{33} = 2$, $a_{12}a_{23}a_{31} = -1$, $a_{13}a_{21}a_{32} = 0$, $a_{13}a_{22}a_{31} = 0$, $a_{11}a_{23}a_{32} = 1 - j$ y $a_{12}a_{21}a_{33} = 1 + j$, así que $\det = 2 - 1 + 0 - 0 - (1 - j) - (1 + j) = -1$.
