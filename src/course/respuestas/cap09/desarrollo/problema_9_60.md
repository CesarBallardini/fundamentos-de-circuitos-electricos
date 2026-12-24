*Planteo.*
En la figura 9.67, desde la entrada se ven el resistor de 25 Ω y la reactancia de $j15\,\Omega$ en serie con el paralelo de dos ramas: la reactancia capacitiva y el resistor de 20 Ω en serie, y el resistor de 30 Ω con la reactancia de $j10\,\Omega$ en serie.
La reactancia capacitiva aparece impresa como «ñj50 Ω»; la «ñ» es un signo menos mal convertido, así que vale $-j50\,\Omega$.
Se pide $\mathbf{Z}_{\text{en}}$.

*Ecuaciones.*

$$
\mathbf{Z}_a = 20 - j50\,\Omega,
\qquad
\mathbf{Z}_b = 30 + j10\,\Omega,
\qquad
\mathbf{Z}_{\text{en}} = 25 + j15 + \frac{\mathbf{Z}_a\mathbf{Z}_b}{\mathbf{Z}_a + \mathbf{Z}_b}
$$

*Solución.*

$$
\mathbf{Z}_a\mathbf{Z}_b = 1100 - j1300,
\qquad
\mathbf{Z}_a + \mathbf{Z}_b = 50 - j40
$$

$$
\mathbf{Z}_a \parallel \mathbf{Z}_b = \frac{1100 - j1300}{50 - j40} = 26.0976 - j5.12195\,\Omega
$$

$$
\mathbf{Z}_{\text{en}} = 51.0976 + j9.87805 = 52.0436\angle 10.9413^\circ\,\Omega
$$

*Verificación.*
Por admitancias: $1/\mathbf{Z}_a = 0.00689655 + j0.0172414\,\text{S}$ y $1/\mathbf{Z}_b = 0.03 - j0.01\,\text{S}$ suman $0.0368966 + j0.00724138 = 0.0376004\angle 11.1038^\circ\,\text{S}$, cuya inversa es $26.5954\angle -11.1038^\circ = 26.0976 - j5.12195\,\Omega$.
Las partes resistivas suman $25 + 26.0976 = 51.0976\,\Omega$, positivas como en toda red pasiva.
La netlist de la caja simula la red a 1 rad/s con una fuente de prueba de 1 A y da la misma impedancia.
