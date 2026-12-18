function problema_18_10()
  % Problema 18.10 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): exponenciales recortadas.
  % a) Exponencial decreciente e^(−t) desde t = 0; b) e^(−|t|) sólo entre −1 y 1.
  % Planteo: a) ∫ e^(−(1 + jω)t) dt de 0 a ∞; b) señal par: 2 Re ∫ e^(−(1 − jω)t) dt entre 0 y 1.
  % Las respuestas son expresiones; el programa las escribe como texto.
  printf('a) X(ω) = %s\n', '$\dfrac{1}{1 + j\omega}$');
  printf('b) Y(ω) = %s\n', ['$\dfrac{2\left[1 - e^{-1}(\cos\omega - \omega\operatorname{sen}\omega)\right]}{1 + ', ...
         '\omega^{2}}$']);
end
