*Planteo.*
Errata del enunciado: con los datos impresos, $R_{Th}$ resulta negativa y la potencia no tiene un máximo finito; se da el valor formal de la fórmula con $\lvert R_{Th} \rvert$.
La fuente de 100 V (con el $+$ arriba) alimenta, por el resistor de 10 kΩ, el nodo $m$, del que baja el resistor de 40 kΩ con $v_o$ ($+$ arriba); $v_o = v_m$.
De $m$ sale el resistor de 22 kΩ hacia el nodo $n$, al que la fuente dependiente $0.003v_o$ inyecta corriente desde la línea inferior; de $n$ bajan el resistor de 30 kΩ y el resistor $R$.
Se retira $R$ y se calcula el equivalente de Thevenin entre $n$ y la referencia; con tensiones en V y resistencias en kΩ, las corrientes van en mA y la fuente vale $3v_o\,\text{mA}$.

*Ecuaciones.*
A circuito abierto, la LCK en $m$ y en $n$:

$$
\frac{100 - v_m}{10} = \frac{v_m}{40} + \frac{v_m - v_n}{22},
\qquad
\frac{v_m - v_n}{22} + 3v_m = \frac{v_n}{30}
$$

Para $R_{Th}$, con la fuente de 100 V en cortocircuito se inyecta 1 mA de prueba en $n$: el mismo sistema, con 0 en lugar de 10 en el primer miembro de la primera ecuación y con 1 mA sumado en el de la segunda.

*Solución.*
A circuito abierto, $v_m = -6.30303\,\text{V}$ y

$$
V_{Th} = v_n = -243.636\,\text{V}
$$

Con la fuente de prueba, $v_m = -0.363636\,\text{V}$ y $v_n = -1.363636\,\text{V}$:

$$
R_{Th} = -1.363636\,\text{k}\Omega
$$

La potencia en $R$, $V_{Th}^2 R/(R + R_{Th})^2$, crece sin límite cuando $R$ se acerca a $\lvert R_{Th} \rvert$.
El valor formal de la fórmula con $\lvert R_{Th} \rvert$ es

$$
R = \lvert R_{Th} \rvert = 1.363636\,\text{k}\Omega,
\qquad
\frac{V_{Th}^2}{4\lvert R_{Th} \rvert} = \frac{243.636^2}{4 \cdot 1363.636} = 10.8824\,\text{W}
$$

*Verificación.*
Con $n$ unido a la referencia, la LCK en $m$, $(100 - v_m)/10 = v_m/40 + v_m/22$, da $v_m = 58.6667\,\text{V}$; por el cortocircuito pasan $v_m/22 + 3v_m = 178.667\,\text{mA}$.
Coincide con $V_{Th}/R_{Th} = -243.636/(-1.363636) = 178.667\,\text{mA}$.
