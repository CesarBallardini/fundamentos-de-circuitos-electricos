*Planteo.*
Se dan tres ganancias en decibeles y se pide el módulo $|\mathbf{H}(\omega)|$ que corresponde a cada una.
En c) el enunciado imprime 104.7 sin unidad; se entiende 104.7 dB.

*Ecuaciones.*
Para una ganancia de tensión, $H_\text{dB} = 20\log_{10}|\mathbf{H}|$, y al despejar

$$
|\mathbf{H}| = 10^{H_\text{dB}/20}
$$

*Solución.*

$$
\text{a)}\ 10^{0.05/20} = 10^{0.0025} = 1.00577,
\qquad
\text{b)}\ 10^{-6.2/20} = 10^{-0.31} = 0.489779,
\qquad
\text{c)}\ 10^{104.7/20} = 10^{5.235} = 171791
$$

*Verificación.*
De vuelta a decibeles, $20\log_{10} 1.00577 = 0.05\,\text{dB}$, $20\log_{10} 0.489779 = -6.2\,\text{dB}$ y $20\log_{10} 171791 = 104.7\,\text{dB}$.
Órdenes de magnitud: $-6\,\text{dB}$ es casi la mitad, así que $-6.2\,\text{dB}$ da algo menos de 0.5; $100\,\text{dB}$ es $10^5$ y los $4.7\,\text{dB}$ restantes multiplican por $10^{0.235} = 1.71791$.
