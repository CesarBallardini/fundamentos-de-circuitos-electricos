function problema_18_39()
  % Problema 18.39 (Alexander y Sadiku, 3.ª ed., sección 18.4): RL serie con una rampa descendente.
  % Rampa descendente de 1 V a 0 entre t = 0 y 1 s, aplicada a un RL serie de 1 kΩ y 1 mH; i es la de la malla.
  % Planteo: Vs = ∫ (1 − t)e^(−jωt) dt entre 0 y 1; I = Vs/(1000 + j0.001ω).
  % Las respuestas son expresiones; el programa las escribe como texto.
  printf('Vs(ω) = %s\n', '$\dfrac{j\omega - 1 + e^{-j\omega}}{(j\omega)^{2}}$');
  printf('I(ω) = %s\n', '$\dfrac{10^{3}(j\omega - 1 + e^{-j\omega})}{(j\omega)^{2}(10^{6} + j\omega)}$');
end
