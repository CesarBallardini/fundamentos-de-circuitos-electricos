function problema_18_22()
  % Problema 18.22 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): propiedad de modulación con seno.
  % Propiedad de modulación con seno.
  % Planteo: sen ω0t = (e^(jω0t) − e^(−jω0t))/2j y corrimiento en frecuencia: (1/2j)[F(ω − ω0) − F(ω + ω0)], y 1/2j
  % = −j/2.
  % La respuesta es una expresión; el programa la escribe como texto.
  printf('resultado = %s\n', ['$\mathcal{F}[f(t)\operatorname{sen}\omega_0t] = \dfrac{j}{2}\left[F(\omega + ', ...
         '\omega_0) - F(\omega - \omega_0)\right]$']);
end
