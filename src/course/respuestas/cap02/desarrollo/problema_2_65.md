*Planteo.*
El medidor de d'Arsonval tiene una resistencia interna $R_m = 1\,\text{k}\Omega$ y llega al fondo de escala con $I_{fe} = 10\,\text{mA}$.
Para convertirlo en un voltímetro de 50 V se le pone en serie un resistor $R_n$: con 50 V entre el terminal $t$ y la línea inferior, la corriente de la serie tiene que ser $I_{fe}$.
Se pide $R_n$.

*Ecuaciones.*
La resistencia total del voltímetro es la que, con 50 V, deja pasar $I_{fe}$:

$$
R_n + R_m = \frac{50}{I_{fe}}
\quad\Rightarrow\quad
R_n = \frac{50}{I_{fe}} - R_m
$$

*Solución.*

$$
R_n = \frac{50}{0.01} - 1000 = 5000 - 1000 = 4000\,\Omega = 4\,\text{k}\Omega
$$

*Verificación.*
Con 50 V, la corriente de la serie es $50/(4000 + 1000) = 10\,\text{mA}$, el fondo de escala.
La tensión del medidor es $1000 \cdot 0.01 = 10\,\text{V}$ y la de $R_n$, $4000 \cdot 0.01 = 40\,\text{V}$: suman 50 V (LTK).
La sensibilidad resultante es $5\,\text{k}\Omega/50\,\text{V} = 100\,\Omega/\text{V}$, igual a $1/I_{fe}$, como corresponde a un voltímetro construido con este medidor.
