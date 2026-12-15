function problema_5_43()
  % Problema 5.43 (Alexander y Sadiku, 3.ª ed., sección 5.6): un sumador de cuatro entradas como promediador.
  % Promediador: Rf/R = 1/4.
  R = 12e3; entradas = 4;
  printf('Rf = %.6g kΩ\n', (R / entradas) * 1e-3);
end
