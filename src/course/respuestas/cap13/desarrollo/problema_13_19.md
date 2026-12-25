*Planteo.*
En la figura 13.88, el transformador tiene la bobina de $j40\,\Omega$ con el punto abajo y la de $j30\,\Omega$ con el punto arriba; la mutua es $j25\,\Omega$.
$\mathbf{I}_1$ entra por el borne superior del primario e $\mathbf{I}_2$ por el del secundario, con $\mathbf{V}_1$ y $\mathbf{V}_2$ con el $+$ arriba.
Se pide la sección T que reemplaza al transformador, con los bornes inferiores unidos.

*Ecuaciones.*
$\mathbf{I}_1$ entra por el borne sin punto del primario e $\mathbf{I}_2$ por el borne con punto del secundario: las corrientes entran por terminales opuestos y la mutua lleva signo menos.

$$
\mathbf{V}_1 = j40\,\mathbf{I}_1 - j25\,\mathbf{I}_2,
\qquad
\mathbf{V}_2 = -j25\,\mathbf{I}_1 + j30\,\mathbf{I}_2
$$

Una T con $\mathbf{Z}_a$ en el primario, $\mathbf{Z}_b$ en el secundario y $\mathbf{Z}_c$ en la rama común da $\mathbf{V}_1 = (\mathbf{Z}_a + \mathbf{Z}_c)\,\mathbf{I}_1 + \mathbf{Z}_c\,\mathbf{I}_2$ y $\mathbf{V}_2 = \mathbf{Z}_c\,\mathbf{I}_1 + (\mathbf{Z}_b + \mathbf{Z}_c)\,\mathbf{I}_2$.

*Solución.*
Al igualar coeficientes, $\mathbf{Z}_c = -j25\,\Omega$ y

$$
\mathbf{Z}_a = j40 - (-j25) = j65\,\Omega,
\qquad
\mathbf{Z}_b = j30 - (-j25) = j55\,\Omega,
\qquad
\mathbf{Z}_c = -j25\,\Omega
$$

La rama común es capacitiva: a la frecuencia dada equivale a un capacitor.

*Verificación.*
Con el secundario en cortocircuito, el transformador da $\mathbf{Z}_\text{ent} = j40 + (25)^2/(j30) = j40 - j20.8333 = j19.1667\,\Omega$, y la T, $j65 + (-j25)(j55)/(j30) = j65 - j45.8333 = j19.1667\,\Omega$.
Con el secundario abierto, las dos dan $j65 - j25 = j40\,\Omega$, la inductancia propia del primario.
