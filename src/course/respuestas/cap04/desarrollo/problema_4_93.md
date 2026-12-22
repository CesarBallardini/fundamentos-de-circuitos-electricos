*Planteo.*
La fuente $v_s$ (con el $+$ arriba) entrega $i_x$ por $R_s$ hacia el nodo $m$, del que baja $R_o$; la fuente dependiente $\beta i_x$ sube desde la línea inferior hasta $m$, en paralelo con $R_o$.
Se pide $i_x$ transformando la fuente dependiente; la variable de control $i_x$ está en la rama de $R_s$, que no se transforma.

*Ecuaciones.*
La fuente $\beta i_x$ en paralelo con $R_o$ equivale a una fuente de tensión $\beta i_x R_o$ en serie con $R_o$, con el $+$ del lado de $m$.
Queda un solo lazo, recorrido por $i_x$; la LTK es

$$
v_s = R_s i_x + R_o i_x + \beta R_o i_x
$$

*Solución.*

$$
i_x = \frac{v_s}{R_s + (1 + \beta)R_o}
$$

*Verificación.*
Sin transformar, la LCK en $m$ da $i_x + \beta i_x = v_m/R_o$, así que $v_m = (1 + \beta)R_o i_x$, y la LTK $v_s = R_s i_x + v_m$ lleva a la misma expresión.
Con valores de prueba, $v_s = 1\,\text{V}$, $R_s = 1\,\text{k}\Omega$, $R_o = 100\,\Omega$ y $\beta = 50$, la fórmula da $i_x = 1/6100 = 0.163934\,\text{mA}$; entonces $v_m = 1 - 0.163934 = 0.836066\,\text{V}$ y por $R_o$ bajan $8.36066\,\text{mA}$, que son $i_x + \beta i_x = 51 \cdot 0.163934\,\text{mA}$.
Caso límite: con $\beta = 0$, $i_x = v_s/(R_s + R_o)$, el lazo de dos resistores.
