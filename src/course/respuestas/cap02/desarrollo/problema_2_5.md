*Planteo.*
La gráfica son tres cuadros en fila sobre una base común, con una diagonal en el primero (de su esquina superior izquierda a la inferior derecha) y otra en el tercero (con la misma inclinación), y un triángulo apoyado sobre los techos del segundo y del tercero, con un segmento vertical desde su vértice hasta el techo.
Se toma como nodo cada vértice del dibujo y como rama cada segmento entre dos vértices consecutivos.
Para contar, se ubica cada vértice en una grilla: columnas $x = 0, 1, 2, 3$, fila inferior $y = 0$, fila de los techos $y = 1$ y el vértice del triángulo en $(2, 2)$.

*Ecuaciones.*
Los lazos independientes de una gráfica conexa con $b$ ramas y $n$ nodos son

$$
l = b - n + 1
$$

*Solución.*
Nodos: cuatro en la base, cuatro en los techos y el vértice del triángulo, $n = 9$.
Ramas, por grupos:

- tres tramos de la base y tres de los techos: 6;
- cuatro lados verticales de los cuadros: 4;
- las dos diagonales: 2;
- los dos lados inclinados del triángulo y el segmento vertical desde su vértice: 3.

En total $b = 6 + 4 + 2 + 3 = 15$, y

$$
l = 15 - 9 + 1 = 7
$$

*Verificación.*
Los lazos independientes se cuentan también como las caras internas de la gráfica plana: dos triángulos en el primer cuadro, el segundo cuadro, dos triángulos en el tercero y dos dentro del triángulo superior, es decir $2 + 1 + 2 + 2 = 7$.
Si se fusiona la esquina inferior izquierda, donde se unen sólo dos ramas, con esas dos ramas en una sola, quedan $n = 8$ y $b = 14$, y el número de lazos no cambia: $14 - 8 + 1 = 7$.
