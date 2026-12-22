*Planteo.*
La gráfica es una estrella de seis puntas formada por dos triángulos superpuestos, uno con el vértice arriba y otro con el vértice abajo, más un conductor exterior que une por la izquierda esos dos vértices.
Los nodos son los ocho puntos marcados: el vértice superior $T$, el inferior $B$, los cuatro cruces de los lados inclinados con las dos líneas horizontales ($UL$, $UR$ arriba y $LL$, $LR$ abajo) y los dos cruces laterales de los lados inclinados entre sí ($L$ y $R$).
Las cuatro puntas laterales no tienen punto: cada una es una esquina dentro de una rama, que sigue de un lado de la punta al otro.
Una rama es cada camino entre dos nodos marcados que no pasa por otro nodo.

*Ecuaciones.*
Para una gráfica conexa con $b$ ramas y $n$ nodos, los lazos independientes son

$$
l = b - n + 1
$$

*Solución.*
El triángulo de vértice superior da siete ramas: $T$–$UL$, $UL$–$L$, $L$–$LL$ (por la punta inferior izquierda), $LL$–$LR$, $LR$–$R$ (por la punta inferior derecha), $R$–$UR$ y $UR$–$T$.
El de vértice inferior da otras siete: $L$–$UL$ (por la punta superior izquierda), $UL$–$UR$, $UR$–$R$ (por la punta superior derecha), $L$–$LL$, $LL$–$B$, $R$–$LR$ y $LR$–$B$.
El conductor exterior es la rama $T$–$B$.
En total

$$
b = 7 + 7 + 1 = 15,
\qquad
n = 8,
\qquad
l = 15 - 8 + 1 = 8
$$

*Verificación.*
Las caras internas de la gráfica plana son los lazos independientes: el hexágono central, los triángulos de las puntas superior e inferior, las cuatro puntas laterales (cada una encerrada por dos ramas entre los mismos dos nodos) y la región entre el conductor exterior y el lado izquierdo de la estrella; son $1 + 2 + 4 + 1 = 8$.
Si se contaran como nodos las cuatro puntas laterales, cada una partiría dos ramas en cuatro: $n = 12$, $b = 15 + 4 = 19$ y $l = 19 - 12 + 1 = 8$, el mismo número de lazos.
